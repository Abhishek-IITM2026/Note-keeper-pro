
<template>
  <div class="app-shell">
    <Navbar />

    <main class="dashboard-grid">
      <section class="editor-panel">
        <div class="panel-heading">
          <p class="eyebrow">{{ editingId ? 'Editing note' : 'New note' }}</p>
          <h1>{{ editingId ? 'Refine your note' : 'Add a note' }}</h1>
        </div>

        <form class="stack" @submit.prevent="addNote">
          <label>
            Title
            <input v-model="title" placeholder="Meeting ideas, book quotes..." />
          </label>

          <label>
            Content
            <textarea v-model="content" placeholder="Write the details here"></textarea>
          </label>

          <div class="button-row">
            <button class="primary-button" type="submit">
              {{ editingId ? 'Save changes' : 'Add note' }}
            </button>
            <button v-if="editingId" class="secondary-button" type="button" @click="resetForm">
              Cancel
            </button>
          </div>
        </form>
      </section>

      <section class="notes-panel">
        <div class="notes-header">
          <div>
            <p class="eyebrow">Library</p>
            <h2>My Notes</h2>
          </div>

          <span class="note-count">{{ notes.length }} notes</span>
        </div>

        <label class="search-field">
          Search
          <input v-model="search" placeholder="Search by title" @input="fetchNotes" />
        </label>

        <div v-if="notes.length" class="notes-list">
          <article v-for="note in notes" :key="note.id" class="note-card">
            <div>
              <h3>{{ note.title }}</h3>
              <p>{{ note.content }}</p>
            </div>

            <div class="card-actions">
              <button class="secondary-button" @click="editNote(note)">Edit</button>
              <button class="danger-button" @click="deleteNote(note.id)">Delete</button>
            </div>
          </article>
        </div>

        <div v-else class="empty-state">
          <h3>No notes yet</h3>
          <p>Add your first note from the editor.</p>
        </div>
      </section>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'
import Navbar from '../components/Navbar.vue'

const notes = ref([])
const title = ref('')
const content = ref('')
const search = ref('')
const editingId = ref(null)

const fetchNotes = async () => {
  const response = await api.get('/notes?search=' + search.value)
  notes.value = response.data
}

const addNote = async () => {
  if (editingId.value) {
    await api.put(`/notes/${editingId.value}`, {
      title: title.value,
      content: content.value
    })

    editingId.value = null
  } else {
    await api.post('/notes', {
      title: title.value,
      content: content.value
    })
  }

  title.value = ''
  content.value = ''

  fetchNotes()
}

const editNote = (note) => {
  editingId.value = note.id
  title.value = note.title
  content.value = note.content
}

const resetForm = () => {
  editingId.value = null
  title.value = ''
  content.value = ''
}

const deleteNote = async (id) => {
  await api.delete(`/notes/${id}`)
  fetchNotes()
}

onMounted(fetchNotes)
</script>
