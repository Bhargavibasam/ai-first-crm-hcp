import { useState } from "react";
import api from "../services/api";


function InteractionForm() {
    const [form, setForm] = useState({
    hcp_name: "",
    interaction_type: "",
    interaction_date: "",
    interaction_time: "",
    attendees: "",
    topics: "",
    materials_shared: "",
    samples_distributed: "",
    sentiment: "",
    outcomes: "",
    follow_up: "",
    summary: ""
});const [savedInteraction, setSavedInteraction] = useState(null);
    const handleChange = (e) => {
        setForm({
            ...form,
            [e.target.name]: e.target.value
        });
    };

    const handleSubmit = async (e) => {
        console.log(form);

        e.preventDefault();

        try {

            const res = await api.post("/interaction/", form);
            setSavedInteraction(res.data);

            alert("Interaction Saved!");

            console.log(res.data);

            setForm({
    hcp_name: "",
    interaction_type: "",
    interaction_date: "",
    interaction_time: "",
    attendees: "",
    topics: "",
    materials_shared: "",
    samples_distributed: "",
    sentiment: "",
    outcomes: "",
    follow_up: "",
    summary: ""
});

        } catch (err) {
            console.log(err);
        }
    };

    return (

        <form onSubmit={handleSubmit}>

            <h2>Structured Interaction Form</h2>

            <input
    type="text"
    name="hcp_name"
    placeholder="HCP Name"
    value={form.hcp_name}
    onChange={handleChange}
/>
<input
    type="text"
    name="interaction_type"
    placeholder="Interaction Type"
    value={form.interaction_type}
    onChange={handleChange}
/>
<input
    type="date"
    name="interaction_date"
    value={form.interaction_date}
    onChange={handleChange}
/>
<input
    type="time"
    name="interaction_time"
    value={form.interaction_time}
    onChange={handleChange}
/>
<input
    type="text"
    name="attendees"
    placeholder="Attendees"
    value={form.attendees}
    onChange={handleChange}
/>
<textarea
    name="topics"
    placeholder="Topics Discussed"
    value={form.topics}
    onChange={handleChange}
/>
<input
    type="text"
    name="materials_shared"
    placeholder="Materials Shared"
    value={form.materials_shared}
    onChange={handleChange}
/>
<input
    type="text"
    name="samples_distributed"
    placeholder="Samples Distributed"
    value={form.samples_distributed}
    onChange={handleChange}
/>
<input
    type="text"
    name="sentiment"
    placeholder="Sentiment"
    value={form.sentiment}
    onChange={handleChange}
/>
<textarea
    name="outcomes"
    placeholder="Outcomes"
    value={form.outcomes}
    onChange={handleChange}
/>
<textarea
    name="follow_up"
    placeholder="Follow Up"
    value={form.follow_up}
    onChange={handleChange}
/>
<textarea
    name="summary"
    placeholder="Summary"
    value={form.summary}
    onChange={handleChange}
/>

            

            
            {savedInteraction && (

    <div
        style={{
            marginTop: "20px",
            padding: "15px",
            border: "1px solid #ccc",
            borderRadius: "10px",
            backgroundColor: "#f8f9fa"
        }}
    >

        <h3>✅ Interaction Saved</h3>

        <p><strong>Doctor:</strong> {savedInteraction.hcp_name}</p>

        <p><strong>Type:</strong> {savedInteraction.interaction_type}</p>

        <p><strong>Date:</strong> {savedInteraction.interaction_date}</p>

        <p><strong>Topic:</strong> {savedInteraction.topics}</p>

        <p><strong>Summary:</strong> {savedInteraction.summary}</p>

    </div>

)}

            <button type="submit">
                Save
            </button>

        </form>
    );
}

export default InteractionForm;