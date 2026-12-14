from dataclasses import dataclass


@dataclass
class UploadedFile:
    filename: str
    content_type: str
    content: bytes
