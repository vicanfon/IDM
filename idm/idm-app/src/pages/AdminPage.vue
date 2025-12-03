<template>
  <div class="admin-container">
    <header class="admin-header">
      <h1><i class="fas fa-shield-alt"></i> Admin Dashboard</h1>
      <div class="header-actions">
        <button @click="refreshMetrics" class="refresh-btn" :class="{ 'is-refreshing': loading }">
          <i class="fas fa-sync-alt"></i> Refresh
        </button>
      </div>
    </header>
    
    <div class="dashboard-layout">
      <!-- System Overview -->
      <div class="admin-card system-overview full-width">
        <h2><i class="fas fa-tachometer-alt"></i> System Overview</h2>
        <div class="metrics-grid">
          <div class="metric-card">
            <div class="metric-icon">
              <i class="fas fa-hdd"></i>
            </div>
            <div class="metric-content">
              <h3>Storage Used</h3>
              <p class="metric-value">{{ formatBytes(metrics.storageUsed) || '0 MB' }}</p>
            </div>
          </div>
          <div class="metric-card">
            <div class="metric-icon">
              <i class="fas fa-database"></i>
            </div>
            <div class="metric-content">
              <h3>Database Status</h3>
              <p class="metric-value" :class="{'status-active': metrics.dbStatus === 'connected', 'status-inactive': metrics.dbStatus === 'disconnected', 'status-error': metrics.dbStatus === 'error'}">
                {{ formatDbStatus(metrics.dbStatus) }}
              </p>
              <p v-if="metrics.dbPing !== null" class="metric-subtext">
                Ping: {{ metrics.dbPing }}ms
              </p>
            </div>
          </div>
        </div>
      </div>

      <!-- Backend Configuration -->
      <div class="admin-card backend-config full-width">
        <h2><i class="fas fa-cogs"></i> Backend Configuration</h2>
        <div class="config-section">
          <div class="config-cards">
            <!-- Identity Hub Configuration -->
            <div class="config-card">
              <div class="card-header">
                <i class="fas fa-id-badge"></i>
                <h3>Identity Hub</h3>
              </div>
              <div class="card-content">
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-server"></i> Host:</span>
                  <span class="param-value">http://192.168.50.231:7081</span>
                </div>
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-sitemap"></i> API:</span>
                  <span class="param-value">api/identity/v1alpha</span>
                </div>
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-link"></i> URL:</span>
                  <span class="param-value">http://192.168.50.231:7081/api/identity/v1alpha</span>
                </div>
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-file-contract"></i> Presentation API:</span>
                  <span class="param-value">api/presentation/v1</span>
                </div>
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-key"></i> API Key:</span>
                  <span class="param-value">c3VwZXItdXNlcg==.c3VwZXItc2VjcmV0LWtleQo=</span>
                </div>
              </div>
            </div>

            <!-- JWT Signer Configuration -->
            <div class="config-card">
              <div class="card-header">
                <i class="fas fa-signature"></i>
                <h3>JWT Signer</h3>
              </div>
              <div class="card-content">
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-key"></i> Private Key:</span>
                  <span class="param-value">app/assets/issuer_private.pem</span>
                </div>
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-lock-open"></i> Public Key:</span>
                  <span class="param-value">app\assets\issuer_public.pem</span>
                </div>
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-file-alt"></i> DID Document (Local):</span>
                  <span class="param-value">app\assets\issuer\did.docker.json</span>
                </div>
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-file-alt"></i> DID Document (K8S):</span>
                  <span class="param-value">app\assets\issuer\did.k8s.json</span>
                </div>
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-file-alt"></i> DID Document:</span>
                  <span class="param-value">app\assets\issuer\did.json</span>
                </div>
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-fingerprint"></i> Dataspace Issuer DID:</span>
                  <span class="param-value">did:web:localhost%3A8370</span>
                </div>
              </div>
            </div>

            <!-- Credentials Configuration -->
            <div class="config-card">
              <div class="card-header">
                <i class="fas fa-certificate"></i>
                <h3>Credentials</h3>
              </div>
              <div class="card-content">
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-fingerprint"></i> Local DID:</span>
                  <span class="param-value">did:web:192.168.50.231%3A7083</span>
                </div>
              </div>
            </div>

            <!-- Database Configuration -->
            <div class="config-card">
              <div class="card-header">
                <i class="fas fa-database"></i>
                <h3>Database</h3>
              </div>
              <div class="card-content">
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-server"></i> Server:</span>
                  <span class="param-value">mongo</span>
                </div>
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-network-wired"></i> Port:</span>
                  <span class="param-value">27017</span>
                </div>
                <div class="param-item">
                  <span class="param-label"><i class="fas fa-database"></i> Database:</span>
                  <span class="param-value">ds2Db</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Recent Activity -->
      <div class="admin-card full-width">
        <h2>Recent Activity</h2>
        <div v-if="recentActivity.length > 0" class="activity-list">
          <div v-for="(activity, index) in recentActivity" :key="index" class="activity-item">
            <div class="activity-icon">
              <i :class="getActivityIcon(activity.type)"></i>
            </div>
            <div class="activity-details">
              <p class="activity-description">{{ activity.description }}</p>
              <p class="activity-timestamp">{{ formatDate(activity.timestamp) }}</p>
            </div>
          </div>
        </div>
        <div v-else class="empty-state">
          <p>No recent activity</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, onBeforeUnmount } from 'vue';
import { useRouter } from 'vue-router';

export default {
  name: 'AdminPage',
  setup() {
    const router = useRouter();
    const metrics = ref({
      storageUsed: 0,
      dbStatus: 'checking',
      dbPing: null
    });
    const recentActivity = ref([]);
    const loading = ref(false);
    const error = ref(null);
    const isMounted = ref(false);
    const dbCheckInterval = ref(null);
    const showPassword = ref(false);
    
    // Backend configuration options
    const backendConfig = ref({
      apiBaseUrl: '',
      authEndpoint: '/authentication/login',
      adminUsername: 'admin',
      adminPassword: '',
      collaborationEndpoint: '/collaboration',
      dataspaceEndpoint: '/dataspaces',
      organizationEndpoint: '/organizations'
    });
    
    // Store original config for reset functionality
    const originalConfig = ref({});
    
    onMounted(() => {
      isMounted.value = true;
      console.log('AdminPage mounted');
      fetchMetrics();
    });
    
    onBeforeUnmount(() => {
      isMounted.value = false;
      console.log('AdminPage unmounting');
    });
    
    // Route change handlers removed as they're not currently used
    
    const checkDatabaseConnection = async () => {
      const startTime = Date.now();
      try {
        // In a real app, this would be an actual API call to check DB connection
        await new Promise(resolve => setTimeout(resolve, Math.random() * 300 + 200)); // Simulate network latency
        const pingTime = Date.now() - startTime;
        
        // Simulate occasional connection issues (1 in 10 chance)
        const isConnected = Math.random() > 0.1;
        
        if (isMounted.value) {
          metrics.value.dbStatus = isConnected ? 'connected' : 'disconnected';
          metrics.value.dbPing = pingTime;
        }
        return isConnected;
      } catch (err) {
        if (isMounted.value) {
          metrics.value.dbStatus = 'error';
          metrics.value.dbPing = null;
        }
        console.error('Database connection check failed:', err);
        return false;
      }
    };

    const fetchMetrics = async () => {
      if (!isMounted.value) return;
      
      loading.value = true;
      error.value = null;
      console.log('Fetching metrics...');
      
      try {
        // Check database connection first
        await checkDatabaseConnection();
        
        // Then fetch other metrics
        await new Promise(resolve => setTimeout(resolve, 500));
        
        if (isMounted.value) {
          metrics.value = {
            ...metrics.value,
            totalUsers: 42,
            activeSessions: 23,
            storageUsed: 1024 * 1024 * 250 // 250MB
          };
          console.log('Metrics loaded:', metrics.value);
        }
      } catch (err) {
        error.value = 'Failed to load metrics';
        console.error('Error fetching metrics:', err);
      } finally {
        if (isMounted.value) {
          loading.value = false;
        }
      }
    };
    
    const formatBytes = (bytes, decimals = 2) => {
      if (bytes === 0) return '0 Bytes';
      const k = 1024;
      const dm = decimals < 0 ? 0 : decimals;
      const sizes = ['Bytes', 'KB', 'MB', 'GB', 'TB'];
      const i = Math.floor(Math.log(bytes) / Math.log(k));
      return parseFloat((bytes / Math.pow(k, i)).toFixed(dm)) + ' ' + sizes[i];
    };
    
    const formatDbStatus = (status) => {
      const statusMap = {
        'connected': 'Connected',
        'disconnected': 'Disconnected',
        'checking': 'Checking...',
        'error': 'Connection Error'
      };
      return statusMap[status] || 'Unknown';
    };
    
    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleString();
    };
    
    const getActivityIcon = (type) => {
      const icons = {
        user: 'fas fa-user',
        system: 'fas fa-cog',
        security: 'fas fa-shield-alt',
        warning: 'fas fa-exclamation-triangle',
        error: 'fas fa-times-circle'
      };
      return icons[type] || 'fas fa-info-circle';
    };
    
    // Toggle password visibility
    const togglePassword = () => {
      showPassword.value = !showPassword.value;
    };
    
    // Load backend configuration
    const loadBackendConfig = async () => {
      try {
        // In a real app, this would fetch from an API or local storage
        // For now, we'll set default values based on what we found in the codebase
        const host = window.location.host;
        const protocol = window.location.protocol;
        const hostname = window.location.hostname;
        
        // Default API base URL from main.js
        let apiBase = `${protocol}//${host}/idm-api`;
        
        // Check if we're on localhost
        if (hostname === "localhost" || host.includes("192.168.")) {
          apiBase = `${protocol}//${hostname}:48087/idm-api`;
        }
        
        backendConfig.value = {
          apiBaseUrl: apiBase,
          authEndpoint: '/authentication/login',
          adminUsername: 'admin',
          adminPassword: '',
          collaborationEndpoint: '/collaboration',
          dataspaceEndpoint: '/dataspaces',
          organizationEndpoint: '/organizations'
        };
        
        // Store original config for reset functionality
        originalConfig.value = { ...backendConfig.value };
        
        console.log('Loaded backend configuration:', backendConfig.value);
      } catch (err) {
        console.error('Failed to load backend configuration:', err);
        error.value = 'Failed to load backend configuration';
      }
    };
    
    // Save backend configuration
    const saveBackendConfig = async (e) => {
      if (e) e.preventDefault();
      
      try {
        console.log('Saving backend configuration:', backendConfig.value);
        
        // In a real app, this would save to an API or local storage
        // For demo purposes, we'll just show a success message
        await new Promise(resolve => setTimeout(resolve, 500)); // Simulate API call
        
        // Update original config after successful save
        originalConfig.value = { ...backendConfig.value };
        
        alert('Backend configuration saved successfully!');
      } catch (err) {
        console.error('Failed to save backend configuration:', err);
        error.value = 'Failed to save backend configuration';
        alert('Failed to save backend configuration: ' + err.message);
      }
    };
    
    // Reset configuration to last saved state
    const resetConfig = () => {
      console.log('Resetting backend configuration');
      backendConfig.value = { ...originalConfig.value };
    };
    
    // Test connection to backend services
    const testConnection = async () => {
      try {
        console.log('Testing connection to backend services');
        
        // In a real app, this would make API calls to test the connection
        // For demo purposes, we'll simulate a successful connection
        await new Promise(resolve => setTimeout(resolve, 800)); // Simulate API call
        
        alert('Connection successful! All backend services are reachable.');
      } catch (err) {
        console.error('Connection test failed:', err);
        alert('Connection test failed: ' + err.message);
      }
    };
    
    // Refresh metrics
    const refreshMetrics = (e) => {
      if (e) e.preventDefault();
      console.log('Refreshing metrics');
      fetchMetrics();
    };
    
    // Add event listener for clicks
    const handleClick = () => {
      // This is intentionally empty as it's used for debugging
      // and we don't need the event parameter
    };
    
    // Initial fetch when component is mounted
    onMounted(() => {
      window.addEventListener('click', handleClick, true);
      fetchMetrics();
      
      // Load backend configuration
      loadBackendConfig();
      
      // Set up periodic database check (every 30 seconds)
      dbCheckInterval.value = setInterval(checkDatabaseConnection, 30000);
      
      // Log the current route
      console.log('Current route:', router.currentRoute.value.path);
    });
    
    // Clean up event listeners and intervals
    onBeforeUnmount(() => {
      window.removeEventListener('click', handleClick, true);
      if (dbCheckInterval.value) {
        clearInterval(dbCheckInterval.value);
      }
    });
    
    // Return all the necessary properties and methods
    return {
      metrics,
      recentActivity,
      loading,
      error,
      backendConfig,
      showPassword,
      refreshMetrics,
      formatDate,
      formatBytes,
      formatDbStatus,
      getActivityIcon,
      togglePassword,
      saveBackendConfig,
      resetConfig,
      testConnection
    };
  }
};
</script>

<style scoped>
.admin-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 1.5rem;
}

/* Header Styles */
.admin-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
  padding-bottom: 1rem;
  border-bottom: 1px solid #eee;
}

.admin-header h1 {
  margin: 0;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: var(--primary-color);
}

.header-actions {
  display: flex;
  gap: 1rem;
}

.refresh-btn {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 1rem;
  background-color: #f5f5f5;
  border: 1px solid #ddd;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
}

.refresh-btn:hover {
  background-color: #e9e9e9;
}

.refresh-btn.is-refreshing i {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

/* Dashboard Layout */
.dashboard-layout {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1.5rem;
}

/* Admin Card Styles */
.admin-card {
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
  padding: 1.5rem;
  overflow: hidden;
}

.admin-card h2 {
  margin-top: 0;
  margin-bottom: 1.5rem;
  color: var(--primary-color);
  font-size: 1.4rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

/* System Overview Styles */
.system-overview .metrics-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1rem;
}

.metric-card {
  background-color: #f9f9f9;
  border-radius: 8px;
  padding: 1.25rem;
  display: flex;
  align-items: center;
  gap: 1rem;
  transition: transform 0.2s, box-shadow 0.2s;
}

.metric-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.metric-icon {
  width: 48px;
  height: 48px;
  background-color: rgba(var(--primary-color-rgb), 0.1);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.5rem;
  color: var(--primary-color);
}

.metric-content {
  flex: 1;
}

.metric-content h3 {
  margin: 0 0 0.5rem 0;
  font-size: 1rem;
  color: var(--text-dark);
}

.metric-value {
  font-size: 1.5rem;
  font-weight: 600;
  margin: 0;
  color: var(--primary-color);
}

.metric-subtext {
  font-size: 0.85rem;
  color: #666;
  margin: 0.25rem 0 0 0;
}

.status-active {
  color: #2ecc71;
}

.status-inactive {
  color: #e74c3c;
}

.status-error {
  color: #e74c3c;
}

/* Backend Config Styles */
.backend-config .config-section {
  padding: 0.5rem;
}

.config-form {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.config-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1.5rem;
}

.config-group {
  border: 1px solid #eee;
  border-radius: 8px;
  padding: 1.25rem;
  background-color: #f9f9f9;
  height: 100%;
  transition: transform 0.2s, box-shadow 0.2s;
}

.config-group:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.group-header {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 1rem;
  padding-bottom: 0.75rem;
  border-bottom: 1px solid #eee;
}

.group-header i {
  color: var(--accent-color);
  font-size: 1.2rem;
}

.group-header h3 {
  margin: 0;
  font-size: 1.2rem;
  color: var(--accent-color);
}

.config-item {
  margin-bottom: 1.25rem;
}

.config-item:last-child {
  margin-bottom: 0;
}

.config-item label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 500;
  color: var(--text-dark);
}

.input-with-icon {
  position: relative;
}

.input-with-icon i {
  position: absolute;
  left: 10px;
  top: 50%;
  transform: translateY(-50%);
  color: #666;
}

.input-with-icon input {
  padding-left: 35px;
}

.config-input {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.9rem;
  transition: all 0.2s;
}

.config-input:focus {
  border-color: var(--primary-color);
  outline: none;
  box-shadow: 0 0 0 2px rgba(var(--primary-color-rgb), 0.2);
}

.password-input {
  position: relative;
  display: flex;
  align-items: center;
}

.password-input i {
  position: absolute;
  left: 10px;
  top: 50%;
  transform: translateY(-50%);
  color: #666;
}

.password-input input {
  padding-left: 35px;
  padding-right: 40px;
}

.toggle-password {
  position: absolute;
  right: 10px;
  top: 50%;
  transform: translateY(-50%);
  background: none;
  border: none;
  color: #666;
  cursor: pointer;
  padding: 0;
  font-size: 1rem;
  transition: color 0.2s;
}

.toggle-password:hover {
  color: var(--primary-color);
}

.form-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
  margin-top: 1.5rem;
  justify-content: flex-end;
}

.action-btn {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.75rem 1.25rem;
  border-radius: 4px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
  border: none;
}

.action-btn.primary {
  background-color: var(--primary-color);
  color: white;
}

.action-btn.primary:hover {
  background-color: var(--primary-color-dark, #0056b3);
}

.action-btn.secondary {
  background-color: #f5f5f5;
  color: #333;
  border: 1px solid #ddd;
}

.action-btn.secondary:hover {
  background-color: #e9e9e9;
}

/* Responsive Adjustments */
@media (max-width: 768px) {
  .admin-container {
    padding: 1rem;
  }
  
  .admin-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 1rem;
  }
  
  .config-grid {
    grid-template-columns: 1fr;
  }
  
  .form-actions {
    justify-content: center;
  }
}

h1 {
  color: var(--primary-color);
  margin-bottom: 2rem;
  text-align: center;
}

h2 {
  color: var(--accent-color);
  margin-bottom: 1.5rem;
  font-size: 1.5rem;
  border-bottom: 1px solid #eee;
  padding-bottom: 0.5rem;
}

.admin-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
  margin: 1.5rem 0;
}

.metrics-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
}

.metric-card {
  background: #fff;
  border-radius: 8px;
  padding: 1.5rem;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  text-align: center;
  position: relative;
  overflow: hidden;
}

.metric-card::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: #e0e0e0;
}

.metric-card[class*="status-"]::after {
  background: var(--status-color, #e0e0e0);
}

.status-active {
  --status-color: #4caf50;
  color: #4caf50;
}

.status-inactive {
  --status-color: #f44336;
  color: #f44336;
}

.status-error {
  --status-color: #ff9800;
  color: #ff9800;
}

.metric-value {
  font-size: 2rem;
  font-weight: bold;
  color: var(--primary-color);
  margin: 0.5rem 0 0;
  transition: color 0.3s ease;
}

.metric-subtext {
  font-size: 0.8rem;
  color: #666;
  margin: 0.25rem 0 0;
}

.action-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.75rem 1.25rem;
  background-color: var(--primary-color);
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.9rem;
  transition: background-color 0.2s;
}

.action-btn:hover {
  background-color: var(--action-button-hover);
}

.action-btn.secondary {
  background-color: #f0f0f0;
  color: var(--text-dark);
}

.action-btn.secondary:hover {
  background-color: #e0e0e0;
}

.activity-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.activity-item {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 6px;
  transition: background-color 0.2s;
}

.activity-item:hover {
  background: #e9ecef;
}

.activity-icon {
  font-size: 1.25rem;
  color: var(--primary-color);
  padding-top: 0.25rem;
}

.activity-details {
  flex: 1;
}

.activity-description {
  margin: 0 0 0.25rem 0;
  color: var(--text-dark);
}

.activity-timestamp {
  margin: 0;
  font-size: 0.8rem;
  color: #666;
}

.empty-state {
  text-align: center;
  padding: 2rem;
  color: #666;
}

.full-width {
  grid-column: 1 / -1;
}

@media (max-width: 768px) {
  .admin-grid {
    grid-template-columns: 1fr;
  }
  
  .action-buttons {
    flex-direction: column;
  }
  
  .action-btn {
    width: 100%;
    justify-content: center;
  }
}

/* Backend Config Cards */
.config-cards {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
}

.config-card {
  background-color: #f9f9f9;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
  transition: transform 0.2s, box-shadow 0.2s;
}

.config-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.card-header {
  background-color: var(--primary-color);
  color: white;
  padding: 1rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.card-header h3 {
  margin: 0;
  font-size: 1.1rem;
}

.card-content {
  padding: 1rem;
}

.param-item {
  margin-bottom: 0.75rem;
  display: flex;
  flex-direction: column;
}

.param-label {
  font-weight: 600;
  color: var(--text-dark);
  margin-bottom: 0.25rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.param-label i {
  color: var(--primary-color);
  width: 16px;
}

.param-value {
  font-family: monospace;
  background-color: rgba(0, 0, 0, 0.03);
  padding: 0.25rem 0.5rem;
  border-radius: 4px;
  word-break: break-all;
}

/* Make the full-width card span all columns */
.full-width {
  grid-column: 1 / -1;
}

/* Responsive adjustments */
@media (min-width: 768px) {
  .dashboard-layout {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .config-cards {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 1200px) {
  .dashboard-layout {
    grid-template-columns: repeat(3, 1fr);
  }
  
  .config-cards {
    grid-template-columns: repeat(4, 1fr);
  }
}
</style>
