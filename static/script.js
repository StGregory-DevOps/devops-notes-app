// Функция для загрузки заметок из базы данных через API
async function fetchNotes() {
    try {
        const response = await fetch('/api/notes');
        const notes = await response.json();
        
        const container = document.getElementById('notesContainer');
        container.innerHTML = ''; // Очищаем контейнер перед выводом
        
        notes.forEach(note => {
            const card = document.createElement('div');
            card.className = 'note-card';
            card.innerHTML = `<h3>${note.title}</h3><p>${note.content}</p>`;
            container.appendChild(card);
        });
    } catch (error) {
        console.error('Ошибка при получении заметок:', error);
    }
}

// Слушаем событие отправки формы
document.getElementById('noteForm').addEventListener('submit', async (e) => {
    e.preventDefault(); // Отменяем перезагрузку страницы
    
    const titleInput = document.getElementById('title');
    const contentInput = document.getElementById('content');
    
    const noteData = {
        title: titleInput.value,
        content: contentInput.value
    };

    try {
        const response = await fetch('/api/notes', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(noteData)
        });

        if (response.ok) {
            titleInput.value = ''; // Очищаем поля формы
            contentInput.value = '';
            fetchNotes(); // Обновляем список заметок на экране
        }
    } catch (error) {
        console.error('Ошибка при отправке заметки:', error);
    }
});

// Запускаем автоматическую загрузку заметок при первом открытии страницы
fetchNotes();
