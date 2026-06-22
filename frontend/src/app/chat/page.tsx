"use client";

import {useEffect, useState} from "react";
import Header from "@/components/Header";
import Sidebar from "@/components/Sidebar";
import ChatInput from "@/components/ChatInput";
import MessageBubble from "@/components/MessageBubble";
import {sendMessage} from "@/services/api";

export default function ChatPage() {
    const [user, setUser] =
        useState<any>();

    const [question, setQuestion] =
        useState("");

    const [messages, setMessages] =
        useState<any[]>([]);

    const [isLoading, setIsLoading] = useState(false);

    useEffect(() => {
    const stored =
        localStorage.getItem(
            "medibot_user"
        );

        if (!stored) return;

        try {
            const user =
                JSON.parse(stored);

            setUser(user);
        } catch {
            console.error(
                "Invalid user in localStorage"
            );
        }
    }, []);


    const send = async () => {
        if (isLoading) return;

        if (!question.trim()) return;

        if (!question.trim()) return;

        setIsLoading(true);
        const currentQuestion = question;

        setMessages((prev) => [
            ...prev,
            {
                role: "user",
                content: currentQuestion,
            },
        ]);

        setQuestion("");

        try {

            console.log(
                "Sending request",
                currentQuestion,
                user.role
            );

            const response =
                await sendMessage(
                    currentQuestion,
                    user.role
                );

            console.log(
                "Backend response",
                response
            );

            setMessages((prev) => [
                ...prev,
                {
                    role: "assistant",
                    content: response.answer,
                    retrievalType:
                    response.retrieval_type,
                    citations:
                        response.sources || [],
                },
            ]);

        } catch (error) {

            console.error(error);

            setMessages((prev) => [
                ...prev,
                {
                    role: "assistant",
                    content:
                        "Unable to reach backend",
                },
            ]);
        } finally {
            setIsLoading(false);
        }
    };

    if (!user) {
        return null;
    }

    return (
        <div className="h-screen flex flex-col bg-slate-100">

            <Header
                username={user.username}
                role={user.role}
            />

            <div className="flex flex-1 overflow-hidden">

                <Sidebar
                    username={user.username}
                    role={user.role}
                />

                <main className="flex-1 flex flex-col">

                    <div className="flex-1 overflow-y-auto p-6">
                        {messages.length === 0 && (
                            <div className="h-full flex items-center justify-center">
                                <div className="text-center max-w-xl">
                                    <h2 className="text-3xl font-bold mb-4">
                                        Welcome to MediBot
                                    </h2>

                                    <p className="text-gray-600">
                                        Ask questions about clinical
                                        guidelines, drug references,
                                        patient information, or
                                        healthcare operations.
                                    </p>

                                    <p className="mt-4 text-sm text-gray-500">
                                        Access to information is
                                        automatically restricted based
                                        on your role.
                                    </p>
                                </div>
                            </div>
                        )}
                        {messages.map(
                            (message, idx) => (
                                <MessageBubble
                                    key={idx}
                                    message={message}
                                />
                            )
                        )}
                        {isLoading && (
                            <div className="flex justify-start mb-4">
                                <div className="bg-white rounded-xl px-4 py-3 shadow">
                                    <div className="animate-pulse">
                                        🤖 MediBot is thinking...
                                    </div>
                                </div>
                            </div>
                        )}

                    </div>

                    <ChatInput
                        value={question}
                        onChange={setQuestion}
                        onSend={send}
                        loading={isLoading}
                    />

                </main>

            </div>

        </div>
    );
}