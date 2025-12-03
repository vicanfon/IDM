<template>
  <!--<dash-button keycloak-uri="https://keycloak.ds2.icelab.cloud" client-id="dashbtn" realm="ds2" 
               portal-url="" app-id="" marketplace-url="" plm-url="" menu-links="" class="hydrated"></dash-button>-->
  <div class="app-container">
    <nav class="main-nav">
      <img src="@/assets/ds2_logo.png" alt="Logo" class="nav-logo" />
      <!-- Submenu for My Agreements -->
      <div v-if="autenticated" class="nav-dropdown">
        <span class="nav-link">Dataspaces</span>
        <div class="dropdown-content">
          <!--<router-link to="/register-dataspace" class="submenu-link">Register Dataspace</router-link>-->
          <!--<router-link to="/dataspaces" class="submenu-link">Dataspaces</router-link>-->
          <router-link to="/dataspaces" class="submenu-link">Dataspace Management</router-link>
          <router-link v-if="currentUser.authority" to="/dataspace-requests" class="submenu-link">Membership Acceptance</router-link>
          <router-link v-if="currentUser.authority" to="/history" class="submenu-link">Collaboration History</router-link>
          <router-link v-if="currentUser['admin']" to="/admin" class="submenu-link">Administration</router-link>
        </div>
      </div>
      <!-- Submenu for My Agreements -->
      <div v-if="autenticated" class="nav-dropdown">
        <span class="nav-link">My Company Credentials</span>
        <div class="dropdown-content">
          <router-link to="/request-credentials" class="submenu-link">Peer Credentials</router-link>
          <router-link to="/wallet" class="submenu-link">Wallet</router-link>
        </div>
      </div>
      <div class="dash-button">
        <dash-button keycloak-uri="https://keycloak.ds2.icelab.cloud" client-id="dashbtn" realm="ds2" authMethod="login-required"
                     portal-url="https://portal.ds2.icelab.cloud" portal-api-url="https://portal-api.ds2.icelab.cloud"
                     show-post-login-text="false" app-id="" marketplace-url="" plm-url=""
                     other-link-type="global" application-display-name="Modules" other-link-display-name="Default Modules"
                     menu-view-type="grid" disable-application-tab="true" class="hydrated"></dash-button>
      </div>
    </nav>
    <router-view @updateEvent="fnUpdateEvent" :kUser="kUser"></router-view>
  </div>
</template>

<script>
  import { userService } from "@/services/UserService.js";
  
  import Constants from "@/utils/Constants.js";

  export default {
    data() {
      return {
        autenticated: false,
        kUser: undefined,
        currentUser: {
          authority: false
        }
      };
    },
    setup() {
      
    },
    mounted() {
      this.fnLoadUser();
    },
    methods: {
      fnUpdateEvent(eventName, eventValue) {
        console.log("Event: ", eventName);
        if (eventName == Constants.ApplicationEvents.LOGIN) {
          this.autenticated = eventValue;
          //alert("redirect to dataspaces page");
        }
        if (eventName == Constants.ApplicationEvents.USER) {
          this.currentUser = eventValue;
          console.log("Current user updated: ", eventValue);
        }
      },
      fnLoadUser() {
        
        var user = userService.getKeycloak();
        //console.log("user:", user);
        if (user && user["authenticated"] === true) {
          this.kUser = user;
          this.autenticated = user["authenticated"];
        }
        else {
          console.log("Wait For Keycloak user");
          //Redirecto to Dataspaces if it is not there
          let uri = window.location.pathname;
          console.log("uri pathname: ", uri);
          if (uri != "/idm/dataspaces")
          {
            this.$router.push({ name: "dataspaces" });
          }
          else{
            setTimeout(this.fnLoadUser, 1000);
          }
        }
      },
    }
  }
</script>

<style type="text/css">
  :root {
    --primary-color: #108e8a;
    --secondary-color: #22d4c5;
    --accent-color: #35495e;
    --success-color: #4CAF50;
    --text-light: #ffffff;
    --text-dark: #4c4d4d;
    --error-color: #ef9a9a; /* Bright red for errors */
    --error-bg-color: #e74c3c; /* Light red background for error messages */
    --error-border-color: #ffa39e; /* Soft red for borders */
    --error-hover-color: #fc0137;
    --warning-color: #fd9e2a;
    --action-button: #22d4c5;
    --action-button-hover: #3aa876;
    --secondary-button: #949393;
    --inactive-gray: #a4a3a3;
    --item-hover: rgba(66, 185, 131, 0.3);
    --border-color: #e0e0e0;
  }
  
  * {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  }

  .app-container {
    min-height: 100vh;
    background: #f5f5f5;
  }

  .nav-dropdown {
    position: relative;
    display: inline-block;
  }

  .dropdown-content {
    display: none;
    position: absolute;
    background-color: var(--primary-color);
    box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
    margin-top: 0.75rem;
    padding: 0.5rem 0;
    border-radius: 4px;
    z-index: 1;
  }

  .nav-dropdown:hover .dropdown-content {
    display: block;
  }

  .submenu-link {
    color: var(--text-light);
    text-decoration: none;
    padding: 0.5rem 1.5rem;
    display: block;
    transition: all 0.3s ease;
    white-space: nowrap;
  }

  .submenu-link:hover {
    background: rgba(255, 255, 255, 0.3);
  }

  .main-nav {
    background: var(--primary-color);
    padding: 1.5rem 2rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  }

  .nav-link {
    color: var(--text-light);
    text-decoration: none;
    padding: 0.8rem 1.5rem;
    margin-right: 1rem;
    border-radius: 4px;
    transition: all 0.3s ease;
  }

  .nav-link:hover {
    background: rgba(255,255,255,0.1);
  }

  .router-link-exact-active {
    background: var(--secondary-color);
    font-weight: 600;
  }

  .nav-logo {
    height: 40px; /* Adjust the size as needed */
    margin-right: 55px; /* Space between the logo and links */
  }

  .bold {
    font-weight: bold !important;
  }
  
  .dash-button {
    float: right;
  }
  
  .action-btn {
    width: 100%;
    padding: 1rem;
    background: var(--secondary-color);
    color: white;
    border: none;
    border-radius: 6px;
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.3s ease;
  }

  .action-btn:hover {
    background: #3aa876;
  }

  .secondary-btn {
    width: fit-content;
    padding: 1rem;
    background: var(--secondary-button);
    color: white;
    border: none;
    border-radius: 6px;
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.3s ease;
  }

  .secondary-btn:hover {
    filter: brightness(105%);
  }

  .secondary-btn-color {
    background: var(--secondary-button);
  }

  .secondary-btn-color:hover {
    background: var(--secondary-button);
    filter: brightness(90%);
  }

  .description {
    color: #666;
    line-height: 1.6;
    margin-bottom: 0.5rem;
  }

  .section-container {
    max-width: 1200px;
    margin: 2rem auto;
    padding: 2rem;
  }

  .collaboration-section {
    background: #f0f0f0;
    padding: 1.5rem;
    border-radius: 8px;
    margin-bottom: 2rem;
  }

  .section-section {
    margin: 2rem auto;
    padding: 2rem;
    background: white;
    border-radius: 12px;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
  }

  .section-list {
    display: grid;
    gap: 1.5rem;
  }

  .section-title {
    color: var(--primary-color);
    text-align: center;
    margin-bottom: 1rem;
    /*margin-top: 2rem;*/
    font-size: 2rem;
  }
  
  .section-card {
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

  .section-id {
    font-size: 1.1rem;
    color: var(--primary-color);
    margin: 0;
  }

  .empty-state {
    text-align: center;
    padding: 1rem;
    background: white;
    border-radius: 8px;
    color: #666;
  }

  .iframe-class {
    width: 100%;
    height: 100%;
    margin-bottom: 1rem;
  }

  .status {
    padding: 0.3rem 0.8rem;
    border-radius: 4px;
    font-size: 0.9rem;
    font-weight: 500;
    margin-bottom: 1rem;
  }

    .status.approved {
      background: #e8f5e9;
      color: #2e7d32;
    }

  .status.accepted {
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

    .status.rejected, .status.revoked {
      background: #fcaaaa;
      color: #e50a0a;
    }

    .status.cancelled {
      background: #fcaaaa;
      color: #e50a0a;
    }

    .status.expired {
      background: #fcaaaa;
      color: #e50a0a;
    }

  /*.connection-details*/
  .section-details {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
    gap: 1.5rem;
    margin-bottom: 1.5rem;
  }

  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.8rem 1.2rem;
    cursor: pointer;
    background: #f0f0f0;
    margin-bottom: 1rem;
  }

  .section-header:hover {
    filter: brightness(97%);
    border-radius: 12px;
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

  .form-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.5rem;
    margin-bottom: 1rem;
  }

  .form-title {
    color: var(--primary-color);
    margin-bottom: 2rem;
    text-align: center;
    font-size: 2rem;
  }

  .form-label {
    display: block;
    margin-bottom: 0.5rem;
    color: var(--accent-color);
    font-weight: 500;
  }
  
  .form-input, .form-select {
    width: 100%;
    padding: 0.5rem;
    border: 2px solid #e0e0e0;
    border-radius: 6px;
    font-size: 1rem;
    transition: border-color 0.3s ease;
  }

  .form-input:focus, .form-select:focus {
    outline: none;
    border-color: var(--secondary-color);
    box-shadow: 0 0 0 3px rgba(66, 185, 131, 0.1);
  }

  .form-select {
    background-color: white;
  }

  .form-input-error {
    border: 2px solid var(--error-color);
    /*box-shadow: 0 0 0 3px var(--error-border-color);*/
    filter: brightness(110%);
    background-color: var(--error-border-color);
  }

  .responsible-info {
    background: #f8f9fa;
    padding: 1rem;
    border-radius: 8px;
    margin-bottom: 1.5rem;
  }

  .responsible-info h4 {
    color: var(--primary-color);
    margin-bottom: 0.5rem;
  }

  .modal-overlay {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0,0,0,0.5);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 1000;
  }

  .modal-content {
    background: white;
    width: 90%;
    max-width: 800px;
    border-radius: 12px;
    padding: 2rem;
    position: relative;
    max-height: 80%;
    overflow-y: auto;
  }

  .modal-body {
  }

  .modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.5rem;
  }

  .modal-header h3 {
    color: var(--primary-color);
    margin: 0;
  }

  .close-btn {
    background: none;
    border: none;
    font-size: 1.5rem;
    cursor: pointer;
    color: #666;
    padding: 0 0.5rem;
  }

  .close-btn:hover {
    color: var(--primary-color);
  }

  .text-area-group {
    grid-column: span 2;
  }

  /******************** START Dataspace Card Classes ********************/
  .dataspace-list {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 1.5rem;
    list-style: none;
  }

  .dataspace-card {
    background: white;
    padding: 1.5rem;
    border-radius: 8px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    cursor: pointer;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
  }

    .dataspace-card:hover {
      transform: translateY(-2px);
      box-shadow: 0 4px 8px rgba(0,0,0,0.15);
    }

  .button-card {
    padding: 1.5rem;
  }

  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    /*margin-bottom: 1rem;*/
    margin-bottom: 0.5rem;
  }

  .dataspace-name {
    color: var(--primary-color);
    font-size: 1.1rem;
    margin: 0;
  }

  .ds2-id {
    font-size: 0.8rem;
    color: #666;
    background: #f5f5f5;
    /*padding: 0.2rem 0.5rem;*/
    border-radius: 4px;
  }

  .dataspace-did {
    color: #666;
    font-size: 0.9rem;
    word-break: break-all;
    /*margin-bottom: 1rem;*/
    margin-bottom: 0.5rem;
  }
  /******************** END Dataspace Card Classes ********************/

  .data-table {
    width: 100%;
    border-collapse: collapse;
    border: solid 1px var(--primary-color);
  }

  .data-table th {
    background-color: var(--primary-color);
    color: white;
  }

  .data-table th, .data-table td {
    padding: 0.5rem;
    text-align: left;
  }

  .data-table td {
    border-left: solid 1px var(--primary-color);
    border-right: solid 1px var(--primary-color);
    border-bottom: solid 1px var(--primary-color);
    background-color: white;
  }

  .file-icon {
    width: 32px;
    height: 32px;
    display: inline;
    cursor: pointer;
  }

  .half {
    width: 48%;
    padding: 0.25rem;
    margin-top: 0.25rem;
    margin-right: 1%;
    margin-left: 1%
  }

  .fit-content {
    width: fit-content;
  }
  .text-red-600 {
    color: rgb(220, 38, 38);
  }

  .text-sm {
    font-size: 0.875rem;
    line-height: 1.25rem;
  }
  .padding-05rem {
    padding: 0.5rem;
  }

  .margin-left-1rem {
    margin-left: 1rem;
  }

  .margin-top-1rem {
    margin-top: 1rem;
  }
  .ml-05 {
    margin-left: 0.5rem;
  }

  .mr-05 {
    margin-right: 0.5rem;
  }

  .error {
    background: var(--error-bg-color);
  }

  .error:hover {
    background: var(--error-hover-color);
  }
  .color-inactive-gray {
    background: var(--inactive-gray);
  }
  
  .in-line {
    display: inline;
  }
  .danger {
    background-color: var(--error-bg-color);
    color: var(--text-light);
  }
    .danger:hover {
      background-color: var(--error-bg-color);
      /*background-color: var(--error-color);*/
      filter: brightness(110%);
    }
  .text-align-center {
    text-align: center !important;
  }
  .text-align-right {
    text-align: right !important;
  }
</style>
