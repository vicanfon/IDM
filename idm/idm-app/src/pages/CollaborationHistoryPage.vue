<template>
  <div class="connections-container">
    <div class="collaboration-section">
      <h2 class="section-title">Collaboration Requests</h2>
      <div v-if="connections.length === 0" class="empty-state">
        <p>No Collaboration Requests Found.</p>
      </div>
      <div v-else class="connections-list">
        <div v-for="request in requestList"
             :key="request.id"
             class="connection-card">
          <div class="card-header">
            <h3 class="connection-id">Collaboration ID: {{ request.id }}</h3>
            <span class="status" :class="request.status.toLowerCase()">{{ request.status }}</span>
          </div>
          <div class="connection-details">
            <!--<div class="detail-group">
              <label>Dataspace:</label>
              <p>{{ request.dataspace.name }}</p>
            </div>-->
            <div class="detail-group">
              <label>Status:</label>
              <p>{{ request.status }}</p>
            </div>
            <div class="detail-group">
              <label>Requester:</label>
              <p>{{ request.request.username }}</p>
            </div>
            <div class="detail-group">
              <label>Requested Date:</label>
              <p>{{ formatDate(request.request.requestDate) }}</p>
            </div>
            <div class="detail-group">
              <label>Resolved At:</label>
              <p>{{ formatDate(request.resolvedAt) }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="collaboration-section">
      <h2 class="section-title">Collaboration History</h2>
      <div v-if="connections.length === 0" class="empty-state">
        <p>No History Collaboration yet.</p>
      </div>
      <div v-else class="connections-list">
        <div v-for="connection in connections"
             :key="connection.connectionId"
             class="connection-card">
          <div class="card-header">
            <h3 class="connection-id">Collaboration ID: {{ connection.id }}</h3>
            <span class="status" :class="connection.status.toLowerCase()">{{ connection.status }}</span>
          </div>
          <div class="connection-details">
            <div class="detail-group">
              <label>Dataspace:</label>
              <p>{{ connection.dataspace.name }}</p>
            </div>
            <div class="detail-group">
              <label>Establishment Date:</label>
              <p>{{ formatDate(connection.establishedAt) }}</p>
            </div>
            <div class="detail-group">
              <label>Expiration Date:</label>
              <p>{{ formatDate(connection.expirationDate) }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
  <toast-component :show="toast.show" :title="toast.title"
                   :message="toast.message" :severity="toast.severity"
                   @onClose="fnCloseToast">
  </toast-component>
</template>
  
<script>
  import ToastComponent from "@/components/ToastComponent.vue";
  import Constants from "@/utils/Constants.js";

  import { userService } from "@/services/UserService.js";
  import { stringHasValue } from "@/utils/Utils.js";
  
  export default {
    emits: ["updateEvent"],
    components: {
      ToastComponent
    },
    props: {
      kUser: Object,
    },
    data() {
      return {
        connections: [],
        requestList: [],
        currentUser: undefined,
        toast: {
          show: false,
          title: "",
          message: "",
          severity: ""
        }
      }
    },
    watch: {
      kUser(newValue) {
        if (newValue && newValue["authenticated"]) {
          this.fnLoad();
        }
      }
    },
    mounted() {
      if (this.kUser && this.kUser["authenticated"]) {
        this.fnLoad();
      }
    },
    methods: {
      async fnLoad() {
        // Load dataspace from API
        userService.getUser(this.$apiBase).then(user => {

          this.currentUser = user;
          if (user && stringHasValue(user["dataspaceId"])) { 
          this.fnLoadConnections();
            this.fnLoadRequests();
          }

        }).catch(error => {
          this.fnShowToast("Unexpected error.", "Error when loading 'User' data.", Constants.ToastValues.DANGER);
          console.error(error);
        });
      },
      fnLoadConnections() {
        //this.connections = JSON.parse(localStorage.getItem('connections') || '[]');

        this.connections = [];

        this.$axios.doGet(`${this.$apiBase}/collaboration/by-dataspace/${this.currentUser["dataspaceId"]}`)
          .then(response => {
            console.log("fnLoadConnections", response);

            this.connections = response;
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when getting loading 'Collaboration Approved'.", Constants.ToastValues.DANGER);
            console.error(error.response);
          });
      },
      fnLoadRequests() {

        this.requestList = [];

        this.$axios.doGet(`${this.$apiBase}/collaboration/request/by-dataspace/${this.currentUser["dataspaceId"]}`)
          .then(response => {
            console.log("fnLoadRequests", response);

            this.requestList = response;
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when getting loading 'Collaboration Requests'.", Constants.ToastValues.DANGER);
            console.error(error.response);
          });
      },
      formatDate(timestamp) {
        return new Date(timestamp).toLocaleString();
      },
      fnShowToast(title, message, severity) {
        // Show the toast
        this.toast.title = title;
        this.toast.message = message;
        this.toast.severity = severity;
        this.toast.show = true;
      },
      fnCloseToast() {
        this.toast.show = false;
        this.toast.title = "";
        this.toast.message = "";
        this.toast.severity = "";
      }
    }
  }
</script>
<style scoped>
  .connections-container {
    max-width: 1200px;
    margin: 2rem auto;
    padding: 2rem;
  }
  
  .connections-list {
    display: grid;
    gap: 1.5rem;
  }
  
  .connection-card {
    background: white;
    padding: 1.5rem;
    border-radius: 8px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  }
  
  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1rem;
  }
  
  .connection-id {
    font-size: 1.1rem;
    color: var(--primary-color);
    margin: 0;
  }
  
  .status {
    padding: 0.3rem 0.8rem;
    border-radius: 4px;
    font-size: 0.9rem;
    font-weight: 500;
  }

    .status.approved {
      background: #e8f5e9;
      color: #2e7d32;
    }

  .status.active {
    background: #e8f5e9;
    color: #2e7d32;
  }

    .status.requested {
      background: #fff3e0;
      color: #ef6c00;
    }

  .status.pending {
    background: #fff3e0;
    color: #ef6c00;
  }


    .status.cancelled {
      background: #fcaaaa;
      color: #e50a0a;
    }

    .status.expired {
      background: #fcaaaa;
      color: #e50a0a;
    }

  .connection-details {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
    gap: 1.5rem;
    margin-bottom: 1.5rem;
  }
  
  .detail-group {
    background: #f8f9fa;
    padding: 1rem;
    border-radius: 6px;
  }
  
  .detail-group label {
    display: block;
    color: var(--accent-color);
    font-size: 0.9rem;
    margin-bottom: 0.5rem;
  }
  
  .credentials-box {
    background: #f8f9fa;
    padding: 1rem;
    border-radius: 6px;
    margin-top: 1rem;
  }
  
  .credentials-box label {
    display: block;
    color: var(--accent-color);
    margin-bottom: 0.5rem;
  }
  
  .credentials-box pre {
    background: white;
    padding: 1rem;
    border-radius: 4px;
    white-space: pre-wrap;
    word-wrap: break-word;
    font-size: 0.85rem;
  }
  
  .empty-state {
    text-align: center;
    padding: 3rem;
    background: white;
    border-radius: 8px;
    color: #666;
  }
  
  @media (max-width: 768px) {
    .connections-container {
      padding: 1rem;
    }
    
    .connection-details {
      grid-template-columns: 1fr;
    }
  }
</style>