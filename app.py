import streamlit as st

if "works" not in st.session_state:
    st.session_state.works = []

works = st.session_state.works

def add_work(name, date, category):
    work = {
        "name": name.strip(),
        "date": date.strip(),
        "category": category.strip()
    }
    works.append(work)

def search_name(name):
    return [work for work in works
            if work["name"].lower() == name.strip().lower()]

def search_category(category):
    return [work for work in works
            if work["category"].lower() == category.strip().lower()]

def display_works():
    return works

st.set_page_config(page_title="Personal Portfolio Library", page_icon="📚")
st.title("📚 Personal Portfolio Library")

choice = st.sidebar.radio("Main Menu", [
    "1. Add a new work",
    "2. Search for a work by name",
    "3. Search for works by category",
    "4. Display all saved works",
    "5. Exit"
])

if choice == "1. Add a new work":
    st.header("Add a new work")
    with st.form("add_form"):
        name = st.text_input("Work name")
        date = st.text_input("Date")
        category = st.text_input("Category")
        submitted = st.form_submit_button("Add work")

    if submitted:
        if name.strip() and date.strip() and category.strip():
            add_work(name, date, category)
            st.success("Work added successfully!")
        else:
            st.warning("Please fill in all fields.")

elif choice == "2. Search for a work by name":
    st.header("Search by name")
    name = st.text_input("Enter work name")
    if st.button("Search"):
        results = search_name(name)
        if results:
            for work in results:
                st.write(work)
        else:
            st.info("Work not found.")

elif choice == "3. Search for works by category":
    st.header("Search by category")
    category = st.text_input("Enter category")
    if st.button("Search"):
        results = search_category(category)
        if results:
            for work in results:
                st.write(work)
        else:
            st.info("No works found in this category.")

elif choice == "4. Display all saved works":
    st.header("All saved works")
    results = display_works()
    if results:
        for work in results:
            st.write(work)
    else:
        st.info("No works saved.")

else:
    st.header("Exit")
    st.success("Goodbye!")
