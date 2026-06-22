import { Citation } from "@/types/chat";

export default function CitationList({
  citations,
}: {
  citations: Citation[];
}) {
  return (
    <div className="mt-4">

      <div className="font-semibold mb-2">
        Sources
      </div>

      <div className="space-y-2">

        {citations.map((c, index) => (
          <div
            key={index}
            className="
              border
              rounded-lg
              p-2
              bg-gray-50
            "
          >
            <div className="font-medium">
              {c.document_name}
            </div>

            <div className="text-sm text-gray-500">
              {c.section_title}
            </div>
          </div>
        ))}

      </div>

    </div>
  );
}