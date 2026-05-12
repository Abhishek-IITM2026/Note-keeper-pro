
<template>
  <div class="auth-shell">
    <section class="auth-hero">
      <div class="brand-mark">NK</div>
      <h1>Notes Keeper Pro</h1>
      <p>Capture ideas, organize drafts, and find your notes again without digging.</p>
    </section>

    <section class="auth-panel">
      <div class="panel-heading">
        <p class="eyebrow">Welcome back</p>
        <h2>Sign in to your workspace</h2>
      </div>

      <form class="stack" @submit.prevent="login">
        <label>
          Email
          <input v-model="email" type="email" placeholder="you@example.com" autocomplete="email" />
        </label>

        <label>
          Password
          <input v-model="password" type="password" placeholder="Enter your password" autocomplete="current-password" />
        </label>

        <button class="primary-button" type="submit">Log in</button>
      </form>

      <p v-if="error" class="form-error">{{ error }}</p>

      <div class="auth-switch">
        <span>New here?</span>
        <RouterLink to="/register">Create an account</RouterLink>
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

const login = async () => {
  try {
    const response = await axios.post(
      'http://127.0.0.1:5000/login?include_auth_token',
      {
        email: email.value,
        password: password.value
      }
    )

    localStorage.setItem(
      'token',
      response.data.response.user.authentication_token
    )

    router.push('/dashboard')

  } catch {
    error.value = 'Invalid credentials'
  }
}
</script>
