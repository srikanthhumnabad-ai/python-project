import streamlit as st

st.set_page_config(page_title="My Library", page_icon="📚", layout="wide")

# ---------------- OOP CLASS ----------------

class Library:

    def __init__(self):
        self.books = [
            {"name": "Ramayanam", "author": "Valmiki Maharshi", "qty":2,
             "image": "https://m.media-amazon.com/images/I/81Bo83kXYCL.jpg"},

            {"name": "Mahabharatham", "author": "veda vyasa", "qty": 3,
             "image": "https://telugubookworld.com/wp-content/uploads/2020/08/Mahabharatam-1.jpg"},

            {"name": "Bhagavat gita", "author": "veda vyasa", "qty": 2,
             "image": "https://assets.prabhupadaworld.com/preview/5e/51_a__preview.jpg"}
        ]

        self.issued = []

    # Add Book
    def add_book(self, name, author, qty, image):
        self.books.append({
            "name": name,
            "author": author,
            "qty": qty,
            "image": image
        })
        st.success("Yes! Book added Successfully🎊")
    # Issue Book
    def issue_book(self, name, student):
        for book in self.books:
            if book["name"] == name and book["qty"] > 0:
                book["qty"] -= 1
                self.issued.append({"book": name, "student": student})
                return True
        return False

    # Return Book
    def return_book(self, name, student):
        for issue in self.issued:
            if issue["book"] == name and issue["student"] == student:
                for book in self.books:
                    if book["name"] == name:
                        book["qty"] += 1
                        break
                self.issued.remove(issue)
                return True
        return False

# ---------------- CREATE OBJECT ----------------

if "library" not in st.session_state:
    st.session_state.library = Library()

lib = st.session_state.library

# ---------------- HEADER ----------------

st.title("📚Innomatics Digital Library Management System👩🏻‍💻🧑🏻‍💻")
st.caption("Manage your books in one place read and Explore the Knowlwdge🫠")
st.divider()

# ---------------- DASHBOARD ----------------

c1, c2, c3 = st.columns(3)

c1.metric("📚 Total Titles", len(lib.books))
c2.metric("✅ Available Books", sum(b["qty"] for b in lib.books))
c3.metric("📕 Issued Books", len(lib.issued))

st.divider()

# ---------------- MENU ----------------

menu = st.sidebar.radio(
    "Library Menu",
    ["Home", "Add Book", "View Books", "Search Book", "Issue Book", "Return Book"]
)

# ---------------- HOME ----------------

if menu == "Home":

    st.header("Welcome to My Library 👋")
    st.write("Manage your books easily using this application.")

    st.info("Select an option from the sidebar to get started.")

    st.subheader("Recently Available Books")

    cols = st.columns(4)

    for i, book in enumerate(lib.books[:4]):
        with cols[i]:
            st.image(book["image"], use_container_width=True)
            st.write("**" + book["name"] + "**")
            st.caption("Author: " + book["author"])
            st.success(f"Available: {book['qty']}")

# ---------------- ADD BOOK ----------------

elif menu == "Add Book":

    st.header("➕ Add New Book")

    with st.form("add"):

        name = st.text_input("Book Name")
        author = st.text_input("Author Name")
        qty = st.number_input("Quantity", min_value=1, step=1)
        image = st.text_input("Book Image URL")

        submit = st.form_submit_button("Add Book")

        if submit:
            if name.strip() == "" or author.strip() == "":
                st.error("Enter book and author names!")
            elif any(b["name"].lower() == name.strip().lower() for b in lib.books):
                st.error("Book already exists!")
            else:
                lib.add_book(name.strip(), author.strip(), int(qty),
                             image.strip() or "https://placehold.co/200x260?text=Book")
                st.success("Book Added Successfully!")

# ---------------- VIEW BOOKS ----------------

elif menu == "View Books":

    st.header("📖 Available Books")

    cols = st.columns(3)

    for i, book in enumerate(lib.books):

        with cols[i % 3]:

            with st.container(border=True):

                st.image(book["image"], use_container_width=True)

                st.subheader(book["name"])
                st.write("Author:", book["author"])

                if book["qty"] > 0:
                    st.success(f"Available: {book['qty']}")
                else:
                    st.error("Out of Stock")

# ---------------- SEARCH BOOK ----------------

elif menu == "Search Book":
    st.header("🔍 Search Books")
    search = st.text_input("Enter Book Name or Author")
    if search:
        found = False

        for book in lib.books:

            if search.lower() in book["name"].lower() or search.lower() in book["author"].lower():

                st.image(book["image"], width=140)
                st.subheader(book["name"])
                st.write("Author:", book["author"])
                st.write("Available:", book["qty"])
                found = True

        if not found:
            st.warning("Book Not Found!")

# ---------------- ISSUE BOOK ----------------

elif menu == "Issue Book":
    st.header("📕 Issue a Book")
    available = [b["name"] for b in lib.books if b["qty"] > 0]
    if available:

        student = st.text_input("Student Name")
        selected = st.selectbox("Select Book", available)
        if st.button("Issue Book"):
            if student.strip() == "":
                st.error("Enter Student Name!")
            elif lib.issue_book(selected, student.strip()):
                st.rerun()
            st.success("Book Issued Successfully!")
    else:
        st.warning("No Books Available!")

# ---------------- RETURN BOOK ----------------

elif menu == "Return Book":
    st.header("📗 Return a Book")

    if lib.issued:
        students = list(set(i["student"] for i in lib.issued))
        student = st.selectbox("Select Student", students)
        student_books = [
            i["book"] for i in lib.issued if i["student"] == student
        ]
        selected = st.selectbox("Select Book", student_books)
        if st.button("Return Book"):
            if lib.return_book(selected, student):
                st.rerun()
            st.success("Book Returned Successfully!")
    else:
        st.info("No Issued Books!")
# ---------------- FOOTER ----------------
st.divider()
st.caption("📚 My Digital Library | Developed using Python OOP and Streamlit")