export interface Citation {
  document_name: string;
  section_title: string;
}

export interface ChatResponse {
  answer: string;
  retrieval_type: "Hybrid RAG" | "SQL RAG";
  sources: Citation[];
}

export interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
  retrievalType?: string;
  citations?: Citation[];
}