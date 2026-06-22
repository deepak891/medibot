from medibot.adapters.docling_adapter import DoclingAdapter


adapter = DoclingAdapter()

document = adapter.parse(
    "./data/documents/general/general_faqs.pdf"
)

print(type(document))
print(document)