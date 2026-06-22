from pathlib import Path
from docling.chunking import HybridChunker
from medibot.adapters.docling_adapter import DoclingAdapter
from medibot.models.document_chunk import DocumentChunk

class IngestionService:

    def __init__(self):
        self.parser = DoclingAdapter()
        self.chunker = HybridChunker()

    def get_chunks(self, document_path: str):
        document = self.parser.parse(document_path)
        print(f"Document loaded: {document.name}")
        chunks = list(
            self.chunker.chunk(document)
        )
        for chunk in chunks[:5]:
            print("=" * 80)
            print("HEADINGS:", chunk.meta.headings)
            print("TEXT:", chunk.text[:300])

        return chunks

    def build_document_chunks(
            self,
            document_path: str,
            collection: str,
            access_roles: list[str]
    ) -> list[DocumentChunk]:
        chunks = self.get_chunks(document_path)
        print(f"Total chunks: {len(chunks)}")
        # Inspect a raw DocChunk
        sample = chunks[2]
        print(f"headings : {sample.meta.headings}")
        print(f"text     : {sample.text[:200]}…")
        result = []

        for chunk in chunks:

            heading = (
                " > ".join(chunk.meta.headings)
                if chunk.meta.headings
                else "Unknown"
            )

            # -------------------------
            # Page number
            # -------------------------
            page_number = None

            if (
                    chunk.meta.doc_items
                    and chunk.meta.doc_items[0].prov
            ):
                page_number = (
                    chunk.meta.doc_items[0]
                    .prov[0]
                    .page_no
                )


            chunk_type = self._detect_chunk_type(
                chunk.text
            )

            embedding_text = (
                f"Section: {heading}\n\n"
                f"{chunk.text}"
            )

            result.append(
                DocumentChunk(
                    text=chunk.text,
                    embedding_text=embedding_text,

                    section_title=heading,
                    chunk_type=chunk_type,

                    source_document=Path(
                        document_path
                    ).name,

                    collection=collection,

                    page_number=page_number,

                    access_roles=access_roles,
                    is_public=len(access_roles) == 0,
                )
            )

        return result

    def _detect_chunk_type(
            self,
            text: str
    ) -> str:

        text = text.strip()

        if "|" in text and "---" in text:
            return "table"

        if (
                text.startswith("```")
                or text.endswith("```")
        ):
            return "code"

        return "text"