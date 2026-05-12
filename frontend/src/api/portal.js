import api from './index'

export function getTourGroups(params) {
  return api.get('/portal/tour-groups/', { params })
}

export function getTourGroup(id) {
  return api.get(`/portal/tour-groups/${id}/`)
}

export function getRoutes() {
  return api.get('/portal/routes/')
}

export function createApplication(data) {
  return api.post('/portal/applications/create/', data)
}

export function lookupApplication(applicationId, name) {
  return api.post('/portal/applications/lookup/', { application_id: applicationId, name })
}

export function addParticipants(applicationId, participants) {
  return api.post(`/portal/applications/${applicationId}/participants/`, { participants })
}

export function completeApplication(applicationId) {
  return api.post(`/portal/applications/${applicationId}/complete/`)
}
