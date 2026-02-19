import streamlit as st


if "books" not in st.session_state:
    
    st.session_state.books = [
        {"title": "The Hobbit", "author": "J.R.R. Tolkien"},
        {"title": "1984", "author": "George Orwell"},
        {"title": "Pride and Prejudice", "author": "Jane Austen"},
        {"title": "To Kill a Mockingbird", "author": "Harper Lee"},
        {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald"}
    ]

st.set_page_config(page_title="Book Manager", page_icon="📚")

st.title("📚 Book Manager App")
st.write("Управлявайте вашата библиотека и проверявайте наличността на книгите.")


st.header("1. Добави нова книга")
col1, col2 = st.columns(2)

with col1:
    new_title = st.text_input("Заглавие", placeholder="пр. Под Игото")
with col2:
    new_author = st.text_input("Автор", placeholder="пр. Иван Вазов")

if st.button("➕ Добави книга"):
    if new_title.strip() == "" or new_author.strip() == "":
        st.warning("Моля, попълнете и двете полета (Заглавие и Автор).")
    else:
        new_book = {"title": new_title.strip(), "author": new_author.strip()}
        st.session_state.books.append(new_book)
        st.success(f"Книгата '{new_title}' беше добавена успешно!")

st.divider()


st.header("2. Провери за книга")
search_input = st.text_input("Въведи заглавие за търсене", key="search")

if st.button("🔍 Провери"):
    if search_input.strip() == "":
        st.warning("Моля, въведете заглавие за проверка.")
    else:
       
        found = any(book['title'].lower() == search_input.lower().strip() for book in st.session_state.books)
        
        if found:
            st.success(f"✅ ' {search_input} ' съществува в базата данни!")
        else:
            st.error(f"❌ ' {search_input} ' НЕ е открита.")

st.divider()


st.header("3. Текущ списък")
if st.session_state.books:
    st.table(st.session_state.books)
else:
    st.info("Списъкът е празен.")

# Бутон за изчистване на всичко (по избор)
if st.button("🗑️ Изчисти целия списък"):
    st.session_state.books = []
    st.rerun()
  
