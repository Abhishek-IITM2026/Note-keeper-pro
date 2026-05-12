
<template>
  <nav class="topbar">
    <div class="topbar-brand">
      <span class="mini-mark">NK</span>
      <div>
        <h2>Notes Keeper</h2>
        <p>Your personal notes workspace</p>
      </div>
    </div>

    <button class="ghost-button" @click="logout">Logout</button>
  </nav>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

const logout = () => {
  localStorage.removeItem('token')
  router.push('/')
}
</script>
