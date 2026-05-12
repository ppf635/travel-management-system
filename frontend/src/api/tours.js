import api from './index'

export function getTourGroups(params) {
  return api.get('/tour-groups/', { params })
}

export function getTourGroup(id) {
  return api.get(`/tour-groups/${id}/`)
}

export function createTourGroup(data) {
  return api.post('/tour-groups/', data)
}

export function updateTourGroup(id, data) {
  return api.put(`/tour-groups/${id}/`, data)
}

export function cancelTourGroup(id) {
  return api.patch(`/tour-groups/${id}/cancel/`)
}
