import { createRouter, createWebHistory } from 'vue-router';
import DataspaceRegistrationPage from '@/pages/DataspaceRegistrationPage.vue';
//import DataspaceAvailable from '@/components/DataspaceAvailable.vue';
import CollaborationHistoryPage from '@/pages/CollaborationHistoryPage.vue';
import LoginPage from '@/pages/LoginPage.vue';
import CollaborationPage from '@/pages/CollaborationPage.vue';
import CompanyRegistration from '@/pages/CompanyRegistration.vue';
import WalletPage from '@/pages/WalletPage.vue';
import AdminPage from '@/pages/AdminPage.vue'; 
import RequestCredentialsPage from '@/pages/RequestCredentialsPage.vue';
import KeycloakValidationPage from '@/pages/KeycloakValidationPage.vue';
import DataspaceRequestsPage from '@/pages/DataspaceRequestsPage.vue';
import DataTesterPage from '@/pages/DataTesterPage.vue';

const routes = [
  { path: '/', redirect: '/dataspaces', name: "root" },
  { path: '/login', component: LoginPage, name: "login" },
  { path: '/register-dataspace', component: DataspaceRegistrationPage, name: "register-dataspace" },
  //{ path: '/dataspaces', component: DataspaceAvailable, name: "dataspaces" },
  { path: '/dataspaces', component: CollaborationPage, name: "dataspaces" },
  { path: '/dataspace-requests', component: DataspaceRequestsPage, name: "dataspace-requests" },
  { path: '/history', component: CollaborationHistoryPage, name: "history" },
  { path: '/register-company', component: CompanyRegistration, name: "register-company" },
  { path: '/request-credentials', component: RequestCredentialsPage, name:"request-credentials" },
  { path: '/wallet', component: WalletPage, name: "wallet" },
  { path: '/admin', component: AdminPage, name: "admin" },
  { path: '/data-tester', component: DataTesterPage, name: "data-tester" },
  //{ path: '/validation-keycloak/:dataspaceId', component: KeycloakValidationPage, name: "validation-keycloak" }, 
  { path: '/validation-keycloak', component: KeycloakValidationPage, name: "validation-keycloak" },
];

const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes
});

export default router;
