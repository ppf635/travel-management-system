import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '../stores/user'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
    meta: { guest: true },
  },
  {
    path: '/',
    component: () => import('../views/Home.vue'),
    redirect: '/dashboard',
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('../views/Dashboard.vue'),
      },
      {
        path: 'routes',
        name: 'Routes',
        component: () => import('../views/Routes.vue'),
        meta: { role: 'route_manager' },
      },
      {
        path: 'tour-groups',
        name: 'TourGroups',
        component: () => import('../views/TourGroups.vue'),
      },
      {
        path: 'applications',
        name: 'Applications',
        component: () => import('../views/Applications.vue'),
        meta: { role: 'receptionist' },
      },
      {
        path: 'applications/new',
        name: 'ApplicationNew',
        component: () => import('../views/ApplicationNew.vue'),
        meta: { role: 'receptionist' },
      },
      {
        path: 'applications/:id',
        name: 'ApplicationDetail',
        component: () => import('../views/ApplicationDetail.vue'),
        meta: { role: 'receptionist' },
      },
      {
        path: 'balance-notices',
        name: 'BalanceNotices',
        component: () => import('../views/BalanceNotices.vue'),
        meta: { role: 'collector' },
      },
      {
        path: 'cancellations',
        name: 'Cancellations',
        component: () => import('../views/Cancellations.vue'),
        meta: { role: 'receptionist' },
      },
      {
        path: 'financial-exports',
        name: 'FinancialExports',
        component: () => import('../views/FinancialExports.vue'),
        meta: { role: 'accountant' },
      },
    ],
  },
  // ── 用户端（无需登录）──
  {
    path: '/portal',
    component: () => import('../views/PortalLayout.vue'),
    meta: { public: true },
    children: [
      {
        path: '',
        name: 'PortalHome',
        component: () => import('../views/portal/PortalHome.vue'),
      },
      {
        path: 'tour-group/:id',
        name: 'PortalTourGroup',
        component: () => import('../views/portal/TourGroupDetail.vue'),
      },
      {
        path: 'apply/:tourGroupId',
        name: 'PortalApply',
        component: () => import('../views/portal/Apply.vue'),
      },
      {
        path: 'my-application',
        name: 'PortalMyApplication',
        component: () => import('../views/portal/MyApplication.vue'),
      },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach(async (to, from, next) => {
  // Public routes and guest routes don't need auth
  if (to.meta.public || to.meta.guest) {
    return next()
  }

  const store = useUserStore()
  if (!store.loaded) {
    await store.fetchUser()
  }
  if (!store.user) {
    return next('/login')
  }
  if (to.meta.role && to.meta.role !== store.user.role) {
    return next('/dashboard')
  }
  next()
})

export default router
