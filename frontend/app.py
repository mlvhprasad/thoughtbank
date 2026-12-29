import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="ThoughtBank",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 ThoughtBank")
st.caption("Your personal AI-powered knowledge assistant")

save_tab, notes_tab, ask_tab = st.tabs(
    ["Save a Note", "My Notes", "Ask ThoughtBank"]
)

# Save a note
with save_tab:
    st.subheader("Save something worth remembering")

    with st.form("save_note_form"):
        title = st.text_input("Note title")
        content = st.text_area("Note content", height=180)
        submitted = st.form_submit_button("Save Note")

        if submitted:
            if not title.strip() or not content.strip():
                st.warning("Please enter both a title and content.")
            else:
                try:
                    response = requests.post(
                        f"{API_URL}/notes",
                        json={"title": title, "content": content},
                        timeout=60
                    )
                    response.raise_for_status()
                    st.success("Note saved successfully!")
                    st.write(response.json())
                except requests.RequestException as error:
                    st.error(f"Could not save note: {error}")

# View notes
with notes_tab:
    st.subheader("Your saved knowledge")

    if st.button("Refresh Notes"):
        st.rerun()

    try:
        response = requests.get(f"{API_URL}/notes", timeout=10)
        response.raise_for_status()
        notes = response.json()

        if not notes:
            st.info("No notes saved yet.")
        else:
            st.write(f"Total notes: {len(notes)}")

            for note in notes:
                with st.expander(
                    f"Note {note['id']}: {note['title']}"
                ):
                    st.write(note["content"])
                    st.caption(f"Created: {note['created_at']}")

    except requests.RequestException as error:
        st.error(f"Could not load notes: {error}")

# Ask ThoughtBank
with ask_tab:
    st.subheader("Ask questions about your saved notes")

    question = st.text_area(
        "What would you like to know?",
        placeholder="Example: What database does ThoughtBank use?"
    )

    if st.button("Ask ThoughtBank"):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            try:
                with st.spinner("Searching your knowledge..."):
                    response = requests.post(
                        f"{API_URL}/ask",
                        json={"question": question},
                        timeout=180
                    )
                    response.raise_for_status()
                    result = response.json()

                st.markdown("### Answer")
                st.write(result["answer"])

                st.markdown("### Sources")

                sources = result.get("sources", [])

                if sources:
                    for source in sources:
                        st.write(
                            f"**Note {source['note_id']}: "
                            f"{source['title']}**"
                        )
                        st.caption(
                            f"Similarity: {source['similarity']}"
                        )
                else:
                    st.info("No relevant saved notes were found.")

            except requests.RequestException as error:
                st.error(f"Could not get an answer: {error}")