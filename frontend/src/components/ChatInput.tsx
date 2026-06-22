interface Props {
    value: string;
    onChange: (v: string) => void;
    onSend: () => void;
    loading: boolean;
}

export default function ChatInput({
                                      value,
                                      onChange,
                                      onSend,
                                      loading
                                  }: Props) {
    return (
        <div className="border-t bg-white p-4">

            <div className="flex gap-2">

                <input
                    value={value}
                    onChange={(e) =>
                        onChange(e.target.value)
                    }
                    placeholder="Ask MediBot..."
                    className="
            flex-1
            border
            rounded-lg
            px-4
            py-3
          "
                />

                <button
                  onClick={onSend}
                  disabled={loading}
                  className="
                    bg-blue-600
                    text-white
                    px-6
                    rounded-lg
                    disabled:bg-gray-400
                    disabled:cursor-not-allowed
                  "
                >
                  {loading ? "Thinking..." : "Send"}
                </button>

            </div>

        </div>
    );
}