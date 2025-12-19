import React, { useEffect, useState } from "react";
import api from "../services/api";

function IdeaPage() {
    const [ideas, setIdeas] = useState([]);
    const [title, setTitle] = useState("");

    // Load ideas when page loads
    useEffect(() => {
        fetchIdeas();
    }, []);

    const fetchIdeas = () => {
        api
            .get("/ideas")
            .then((res) => {
                console.log("API Response:", res.data);
                setIdeas(res.data);
            })
            .catch((err) => {
                console.error("API Error:", err);
            });
    };

    const handleSubmit = (e) => {
        e.preventDefault();

        if (!title) {
            alert("Title is required");
            return;
        }

        api
            .post("/ideas", {
                title: title,
                description: "",
                status: "Draft",
            })
            .then(() => {
                setTitle("");
                fetchIdeas(); // reload list
            })
            .catch((err) => {
                console.error("Create Error:", err);
            });
    };

    const moveStatus = (idea) => {
        let nextStatus = "Draft";

        if (idea.status === "Draft") nextStatus = "Scheduled";
        else if (idea.status === "Scheduled") nextStatus = "Published";

        api
            .put(`/ideas/${idea.id}`, {
                title: idea.title,
                description: "",
                status: nextStatus,
            })
            .then(() => {
                fetchIdeas();
            })
            .catch((err) => {
                console.error("Update Error:", err);
            });
    };


    return (
        <div style={{ padding: "20px" }}>
            <h1>Create Content Idea</h1>

            <form onSubmit={handleSubmit}>
                <input
                    type="text"
                    placeholder="Enter idea title"
                    value={title}
                    onChange={(e) => setTitle(e.target.value)}
                />
                <button type="submit">Save</button>
            </form>

            <hr />

            <h1>Content Ideas</h1>

            {ideas.length === 0 ? (
                <p>No ideas found</p>
            ) : (
                <ul>
                    {ideas.map((idea) => (
                        <li key={idea.id}>
                            {idea.title} — <b>{idea.status}</b>{" "}
                            {idea.status !== "Published" && (
                                <button onClick={() => moveStatus(idea)}>
                                    Move to next
                                </button>
                            )}
                        </li>

                    ))}
                </ul>
            )}
        </div>
    );
}

export default IdeaPage;
