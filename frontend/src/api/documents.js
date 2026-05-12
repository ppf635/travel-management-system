import api from './index'

export function getBalanceNotices(params) {
  return api.get('/balance-notices/', { params })
}

export function generateBalanceNotices() {
  return api.post('/balance-notices/generate/')
}

export function printBalanceNotice(id) {
  return api.post(`/balance-notices/${id}/print/`)
}

export function payBalanceNotice(id) {
  return api.post(`/balance-notices/${id}/pay/`)
}

export function getFinancialExports() {
  return api.get('/financial-exports/')
}

export function generateFinancialExport() {
  return api.post('/financial-exports/generate/')
}
