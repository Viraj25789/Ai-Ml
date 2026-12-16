"""Transcript retrieval with automatic Supadata -> FreeTranscriptAPI failover."""

import logging
import os
import re
import time
from typing import Any

import requests

logger = logging.getLogger(__name__)

VIDEO_ID_PATTERN = re.compile(r"^[A-Za-z0-9_-]{11}$")
SUPADATA_URL = "https://api.supadata.ai/v1/transcript"
FREETRANSCRIPT_URL = "https://api.freetranscriptapi.com/v1/transcript"
REQUEST_TIMEOUT = 20
SUPADATA_JOB_TIMEOUT = 75
POLL_INTERVAL = 2


class TranscriptProviderError(RuntimeError):
    """Raised when a transcript provider cannot return usable captions."""


class ProviderUnavailable(TranscriptProviderError):
    """Raised when a provider is temporarily unavailable or quota-limited."""


class TranscriptNotFound(TranscriptProviderError):
    """Raised when a provider confirms that no transcript is available."""


def _response_json(response: requests.Response) -> dict[str, Any]:
    try:
        data = response.json()
    except ValueError as error:
        raise ProviderUnavailable("Transcript provider returned invalid JSON.") from error
    return data if isinstance(data, dict) else {}


def _extract_text(data: dict[str, Any], provider: str) -> str | None:
    """Normalize either provider's transcript response into plain text."""
    raw = data.get("content") if provider == "Supadata" else data.get("transcript")

    if isinstance(raw, str):
        result = raw.strip()
        return result or None

    if isinstance(raw, list):
        parts = []
        for segment in raw:
            if isinstance(segment, dict):
                value = segment.get("text")
            else:
                value = None
            if isinstance(value, str) and value.strip():
                parts.append(value.strip())
        result = " ".join(parts).strip()
        return result or None

    return None


def _supadata_transcript(video_id: str, api_key: str) -> str | None:
    """Fetch existing captions from Supadata; never request paid AI generation."""
    headers = {"x-api-key": api_key}
    params = {
        "url": f"https://www.youtube.com/watch?v={video_id}",
        "lang": "en",
        "text": "true",
        "mode": "native",
    }

    try:
        response = requests.get(
            SUPADATA_URL, headers=headers, params=params, timeout=REQUEST_TIMEOUT
        )
    except requests.RequestException as error:
        raise ProviderUnavailable("Supadata could not be reached.") from error

    data = _response_json(response)
    error_code = str(data.get("error", "")).lower()

    if response.status_code in (402, 429) or error_code in {
        "limit-exceeded", "upgrade-required"
    }:
        raise ProviderUnavailable("Supadata quota or rate limit has been reached.")

    if response.status_code >= 500:
        raise ProviderUnavailable("Supadata is temporarily unavailable.")

    if response.status_code == 401 or error_code == "unauthorized":
        raise TranscriptProviderError(
            "Supadata rejected its API key. Check SUPADATA_API_KEY in Streamlit Secrets."
        )

    if response.status_code == 202 or data.get("jobId"):
        job_id = data.get("jobId")
        if not isinstance(job_id, str) or not job_id:
            raise ProviderUnavailable("Supadata returned an invalid transcript job.")

        deadline = time.monotonic() + SUPADATA_JOB_TIMEOUT
        while time.monotonic() < deadline:
            time.sleep(POLL_INTERVAL)
            try:
                job_response = requests.get(
                    f"{SUPADATA_URL}/{job_id}",
                    headers=headers,
                    timeout=REQUEST_TIMEOUT,
                )
            except requests.RequestException as error:
                raise ProviderUnavailable("Supadata transcript job could not be checked.") from error

            job_data = _response_json(job_response)
            status = str(job_data.get("status", "")).lower()
            if status == "completed":
                data = job_data.get("result") if isinstance(job_data.get("result"), dict) else job_data
                break
            if status == "failed":
                job_error = job_data.get("error")
                if isinstance(job_error, dict):
                    job_error = job_error.get("error") or job_error.get("message")
                if str(job_error).lower() in {"limit-exceeded", "upgrade-required"}:
                    raise ProviderUnavailable("Supadata quota or rate limit has been reached.")
                raise TranscriptNotFound("Supadata could not produce a transcript for this video.")
        else:
            raise ProviderUnavailable("Supadata transcript processing took too long.")

    elif response.status_code == 206 or error_code == "transcript-unavailable":
        raise TranscriptNotFound("Supadata has no native captions for this video.")

    elif response.status_code == 404 or error_code == "not-found":
        raise TranscriptNotFound("Supadata could not find captions for this video.")

    elif not response.ok:
        raise ProviderUnavailable(f"Supadata returned HTTP {response.status_code}.")

    transcript = _extract_text(data, "Supadata")
    if not transcript:
        raise TranscriptNotFound("Supadata returned no usable transcript.")
    return transcript


def _freetranscript_transcript(video_id: str) -> str | None:
    """Use FreeTranscriptAPI's anonymous tier as the automatic backup."""
    try:
        response = requests.get(
            FREETRANSCRIPT_URL,
            params={"video_url": video_id, "lang": "en", "format": "json"},
            timeout=REQUEST_TIMEOUT,
        )
    except requests.RequestException as error:
        raise ProviderUnavailable("FreeTranscriptAPI could not be reached.") from error

    data = _response_json(response)
    error_data = data.get("error")
    error_code = (
        str(error_data.get("code", "")).lower()
        if isinstance(error_data, dict)
        else str(error_data or "").lower()
    )

    if response.status_code == 429 or error_code in {
        "rate_limit_exceeded", "anonymous_daily_cap_exceeded"
    }:
        raise ProviderUnavailable("FreeTranscriptAPI's free request limit has been reached.")

    if response.status_code >= 500:
        raise ProviderUnavailable("FreeTranscriptAPI is temporarily unavailable.")

    if response.status_code == 404 or error_code == "video_not_found":
        raise TranscriptNotFound("FreeTranscriptAPI found no captions for this video.")

    if not response.ok:
        message = error_data.get("message") if isinstance(error_data, dict) else error_data
        raise TranscriptProviderError(
            f"FreeTranscriptAPI returned HTTP {response.status_code}: {message or 'request failed'}"
        )

    transcript = _extract_text(data, "FreeTranscriptAPI")
    if not transcript:
        raise TranscriptNotFound("FreeTranscriptAPI returned no usable transcript.")
    return transcript


def fetch_youtube_transcript(video_id: str) -> tuple[str, str]:
    """Return (transcript, provider) with automatic provider failover."""
    if not isinstance(video_id, str) or not VIDEO_ID_PATTERN.fullmatch(video_id):
        raise ValueError("Invalid YouTube video ID.")

    supadata_key = os.getenv("SUPADATA_API_KEY", "").strip()
    if not supadata_key:
        try:
            import streamlit as st
            supadata_key = str(st.secrets.get("SUPADATA_API_KEY", "")).strip()
        except Exception:
            supadata_key = ""

    failures = []

    if supadata_key:
        try:
            transcript = _supadata_transcript(video_id, supadata_key)
            return transcript, "Supadata"
        except TranscriptNotFound as error:
            failures.append(f"Supadata: {error}")
            logger.info("Supadata has no transcript for %s; trying backup.", video_id)
        except ProviderUnavailable as error:
            failures.append(f"Supadata: {error}")
            logger.warning("Supadata unavailable for %s; switching to backup: %s", video_id, error)
        except TranscriptProviderError:
            raise
    else:
        failures.append("Supadata: API key is not configured.")
        logger.warning("SUPADATA_API_KEY is missing; using FreeTranscriptAPI backup.")

    try:
        transcript = _freetranscript_transcript(video_id)
        return transcript, "FreeTranscriptAPI"
    except (ProviderUnavailable, TranscriptNotFound, TranscriptProviderError) as error:
        failures.append(f"FreeTranscriptAPI: {error}")
        logger.warning("FreeTranscriptAPI failed for %s: %s", video_id, error)

    detail = " ".join(failures)
    raise RuntimeError(
        "Automatic transcript retrieval failed. Both transcript providers were unable "
        "to return captions. Please try again later or use the manual transcript option. "
        + detail
    )


def get_youtube_transcript(video_id: str) -> str | None:
    """Backward-compatible helper returning transcript text only."""
    transcript, _provider = fetch_youtube_transcript(video_id)
    return transcript
