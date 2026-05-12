
<template>
  <div class="auth-shell">
    <section class="auth-hero">
      <div class="brand-mark">NK</div>
      <h1>Build your note library</h1>
      <p>Create a private space for quick thoughts, project notes, and useful references.</p>
    </section>

    <section class="auth-panel">
      <div class="panel-heading">
        <p class="eyebrow">Get started</p>
        <h2>Create your account</h2>
      </div>

      <form class="stack" @submit.prevent="register">
        <label>
          Email
          <input v-model="email" type="email" placeholder="you@example.com" autocomplete="email" />
        </label>

        <label>
          Password
          <input v-model="password" type="password" placeholder="Choose a password" autocomplete="new-password" />
        </label>

        <button class="primary-button" type="submit">Sign up</button>
      </form>

      <p v-if="error" class="form-error">{{ error }}</p>

      <div class="auth-switch">
        <span>Already have an account?</span>
        <RouterLink to="/">Log in</RouterLink>
      </div>
    </section>
  </div>
</template>

<script setup>
import axios from 'axios'
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const email = ref('')
const password = ref('')
const error = ref('')
const router = useRouter()

const register = async () => {
  try {
    await axios.post('http://127.0.0.1:5000/register', {
      email: email.value,
      password: password.value
    })

    router.push('/')
  } catch {
    error.value = 'Could not create account. Try a different email.'
  }
}
</script>
