import api from './index'

export function getCancellations() {
  return api.get('/cancellations/')
}

export function createCancellation(data) {
  return api.post('/cancellations/create/', data)
}
