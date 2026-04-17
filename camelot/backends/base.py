"""Classes and functions for the ImageConversionBackend backends."""

class ConversionBackend:

    def installed(self) -> bool:
        pass

    def convert(self, pdf_path: str, png_path: str, resolution: int=300) -> None:
        pass
