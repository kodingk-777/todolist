import streamlit as st

st.set_page_config(page_title="My To-Do", page_icon="✅")

# keep tasks between interactions
if "todos" not in st.session_state:
    st.session_state.todos = []

st.title("My To-Do")
new = st.text_input("Add a task")
add = st.button("Add")
if add:
    if new.strip():
        st.session_state.todos.append(new.strip())
        st.success(f"Added: {new.strip()}")
        st.rerun()
    else:
        st.warning("Type something first.")

st.divider()
st.subheader("Tasks")
if not st.session_state.todos:
    st.write("No tasks yet.")
else:
    # show tasks with Done/Remove buttons
    for i, item in enumerate(st.session_state.todos, start=1):
        col1, col2, col3 = st.columns([6,2,2])
        col1.write(f"{i}. {item}")
        if col2.button("Done", key=f"done_{i}"):
            st.session_state.todos.pop(i-1)
            st.rerun()
        if col3.button("Remove", key=f"rm_{i}"):
            try:
                st.session_state.todos.remove(item)
                st.rerun()
            except ValueError:
                st.error("Already removed?")

if st.button("Clear All"):
    st.session_state.todos.clear()
    st.success("Cleared.")
