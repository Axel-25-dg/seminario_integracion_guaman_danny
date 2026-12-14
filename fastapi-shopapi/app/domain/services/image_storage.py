from abc import ABC, abstractmethod

from app.domain.entities.uploaded_file import UploadedFile


class ImageStorage(ABC):
    @abstractmethod
    def validate(self, file: UploadedFile) -> str | None: ...

    @abstractmethod
    def save(self, file: UploadedFile, subdir: str) -> str: ...
