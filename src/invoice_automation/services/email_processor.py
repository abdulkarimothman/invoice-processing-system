from invoice_automation.dto.attachment_dto import (
    AttachmentStatus,
    EmailAttachmentDTO,
)


class EmailProcessor:
    MAX_ATTACHMENT_SIZE = 15 * 1024 * 1024

    SUPPORTED_CONTENT_TYPES = {
        "application/pdf",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "image/png",
        "image/jpeg",
    }

    @classmethod
    def validate_attachment_size(cls, size_bytes: int) -> bool:
        return size_bytes <= cls.MAX_ATTACHMENT_SIZE

    @classmethod
    def validate_attachment_type(cls, content_type: str) -> bool:
        return content_type in cls.SUPPORTED_CONTENT_TYPES

    @classmethod
    def get_attachment_status(
        cls,
        size_bytes: int,
        content_type: str,
    ) -> AttachmentStatus:
        if not cls.validate_attachment_size(size_bytes):
            return AttachmentStatus.TOO_LARGE

        if not cls.validate_attachment_type(content_type):
            return AttachmentStatus.UNSUPPORTED

        return AttachmentStatus.PENDING

    @classmethod
    def process_attachment(
        cls,
        attachment: EmailAttachmentDTO,
    ) -> EmailAttachmentDTO:
        status = cls.get_attachment_status(
            size_bytes=attachment.size_bytes,
            content_type=attachment.content_type,
        )

        return attachment.model_copy(update={"processing_status": status})
