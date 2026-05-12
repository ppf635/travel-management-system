import { defineStore } from 'pinia'
import { ref } from 'vue'
import { getMe } from '../api/auth'

export const useUserStore = defineStore('user', () => {
  const user = ref(null)
  const loaded = ref(false)

  async function fetchUser() {
    try {
      const res = await getMe()
      user.value = res.data
    } catch {
      user.value = null
    } finally {
      loaded.value = true
    }
  }

  function clearUser() {
    user.value = null
  }

  return { user, loaded, fetchUser, clearUser }
})
