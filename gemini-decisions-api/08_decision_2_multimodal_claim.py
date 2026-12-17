"""Evaluate a claim with text and one or more image, PDF, audio, or video attachments."""

import argparse

from decision_client import create_client, media_block, print_result


QUESTIONS = {
    "approve": {"type": "noul", "instructions": "Approve this claim?"},
    "tier": {
        "type": "choice",
        "instructions": "Select handling tier.",
        "criteria": {"fast": "Auto", "manual": "Review"},
    },
    "severity": {
        "type": "score",
        "instructions": "Rate damage severity.",
        "criteria": ["None", "Minor", "Major"],
    },
}


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--claim", default="Claim #904", help="Claim text and any approval policy")
    parser.add_argument("--image", help="Local image path or HTTPS/Files API URI")
    parser.add_argument("--document", help="Local PDF path or HTTPS/Files API URI")
    parser.add_argument("--audio", help="Local audio path or HTTPS/Files API URI")
    parser.add_argument("--video", help="Local video path or HTTPS/Files API URI")
    parser.add_argument("--image-mime-type", default="image/jpeg")
    parser.add_argument("--audio-mime-type", default="audio/mp3")
    parser.add_argument("--video-mime-type", default="video/mp4")
    args = parser.parse_args(argv)
    if not args.claim.strip():
        parser.error("--claim must not be empty")
    if not any((args.image, args.document, args.audio, args.video)):
        parser.error("provide at least one of --image, --document, --audio, or --video")

    blocks = [{"type": "text", "text": args.claim + "\n"}]
    try:
        for source, media_type, mime_type, resolution in (
            (args.image, "image", args.image_mime_type, "medium"),
            (args.document, "document", "application/pdf", None),
            (args.audio, "audio", args.audio_mime_type, None),
            (args.video, "video", args.video_mime_type, "low"),
        ):
            if source:
                blocks.append(media_block(source, media_type, mime_type, resolution))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    with create_client() as client:
        result = client.decisions.create(
            model="gemini-decision-2",
            input=blocks,
            questions=QUESTIONS,
        )
    print("model: gemini-decision-2")
    print_result(result)


if __name__ == "__main__":
    main()
