import RetrievalBadge from "./RetrievalBadge";
import CitationList from "./CitationList";
import { Message } from "@/types/chat";
import ReactMarkdown from "react-markdown";

export default function MessageBubble({
  message,
}: {
  message: Message;
}) {
  const isUser =
    message.role === "user";

  return (
    <div
      className={`mb-6 flex ${
        isUser
          ? "justify-end"
          : "justify-start"
      }`}
    >
      <div
        className={`
          max-w-3xl
          rounded-xl
          p-4
          shadow-sm
          ${
            isUser
              ? "bg-blue-600 text-white"
              : "bg-white"
          }
        `}
      >
      <div className="prose prose-sm max-w-none">
        <ReactMarkdown>
          {message.content}
        </ReactMarkdown>
      </div>

        {!isUser &&
          message.retrievalType && (
            <div className="mt-3">
              <RetrievalBadge
                type={message.retrievalType}
              />
            </div>
          )}

        {!isUser &&
          message.citations && (
            <CitationList
              citations={message.citations}
            />
          )}
      </div>
    </div>
  );
}