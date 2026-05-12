import api from './index'

export function getRoutes() {
  return api.get('/routes/')
}

export function getRoute(id) {
  return api.get(`/routes/${id}/`)
}

export function createRoute(data) {
  return api.post('/routes/', data)
}

export function updateRoute(id, data) {
  return api.put(`/routes/${id}/`, data)
}

export function deactivateRoute(id) {
  return api.patch(`/routes/${id}/deactivate/`)
}

export function publishPrice(id) {
  return api.post(`/routes/${id}/publish-price/`)
}

export function getPriceHistory(id) {
  return api.get(`/routes/${id}/price-history/`)
}
