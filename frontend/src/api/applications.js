import api from './index'

export function getApplications(params) {
  return api.get('/applications/', { params })
}

export function getApplication(id) {
  return api.get(`/applications/${id}/`)
}

export function createApplication(data) {
  return api.post('/applications/', data)
}

export function payDeposit(id) {
  return api.post(`/applications/${id}/pay-deposit/`)
}

export function addParticipants(id, participants) {
  return api.post(`/applications/${id}/participants/`, { participants })
}

export function updateParticipant(id, data) {
  return api.put(`/applications/participants/${id}/`, data)
}

export function completeApplication(id) {
  return api.post(`/applications/${id}/complete/`)
}
