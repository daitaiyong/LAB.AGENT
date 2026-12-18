//  存储token、存储用户信息、获取token、用户信息，删除token、用户信息这些作用
const TOKEN_KEY = 'token'
const USER_KEY = 'userInfo'

export function getToken() {
  const token = localStorage.getItem(TOKEN_KEY)
  if (!token || token === 'undefined' || token === 'null' || token === '') {
    return null
  }
  return token
}

export function setToken(token) {
  // 如果 token 是空，或者字符串 "undefined"，直接不存
  if (!token || token === 'undefined') {
    console.error('存入 Token 失败：token 为空或 undefined！')
    return
  }
  localStorage.setItem(TOKEN_KEY, token)
}

export function removeToken() {
  localStorage.removeItem(TOKEN_KEY)
}

export function getUserInfo() {
  const str = localStorage.getItem(USER_KEY)
  if (!str || str === 'undefined' || str === 'null' || str === '') {
    return null
  }
  try {
    return JSON.parse(str)
  } catch (error) {
    console.log('解析用户信息失败:', error)
    return null
  }
}

export function setUserInfo(userInfo) {
  if (!userInfo || userInfo === 'undefined') {
    console.error('存入 UserInfo 失败：userInfo 为空！')
    return
  }
  localStorage.setItem(USER_KEY, JSON.stringify(userInfo))
}

export function removeUserInfo() {
  localStorage.removeItem(USER_KEY)
}

// 登出
export function logout() {
  removeToken()
  removeUserInfo()
}
