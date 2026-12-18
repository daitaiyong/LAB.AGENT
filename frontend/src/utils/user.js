// 仅供页面  setup 函数使用
import { ref } from 'vue'
import { getUserInfo, setToken, setUserInfo } from './auth'

const userInfo = ref(getUserInfo() || {}) // 响应式对象 可以随时更新最新的值

export function useUser() {
  function saveLoginData(data) {
    const realData = data.data || data
    setToken(realData.token)
    setUserInfo(realData.user)
    userInfo.value = realData.user
  }

  function updateUser(user) {
    setUserInfo(user)
    userInfo.value = user
  }

  function reloadUser() {
    userInfo.value = getUserInfo()
  }

  return {
    userInfo,
    saveLoginData,
    updateUser,
    reloadUser
  }
}
