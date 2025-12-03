<template>
  <div class="collaboration-container">
    <div class="collaboration-section">
      <h2 class="section-title">Membership requests</h2>
      <div v-if="organization.loading" class="loading-indicator">
        <p>Loading Membership Requests...</p>
      </div>
      <div v-else-if="organization.error" class="error-message">
        <h3>Error Loading Data</h3>
        <p>{{ error }}</p>
        <button @click="fetchMembershipRequests" class="retry-btn">Retry</button>
      </div>
      <div v-else-if="orgRequestList.length === 0" class="empty-state">
        <p>No Requests found.</p>
      </div>
      <div v-else class="table-container">
        <table class="section-table">
          <thead>
            <tr>
              <th>Organization</th>
              <th>Requested By</th>
              <th>Requested Date</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="request in orgRequestList"
                :key="request.id">
              <td>{{ request.organization[0].name }}</td>
              <td>
                <p>👤 {{ request.organization[0].responsible.name }}</p>
                <p>📧 {{ request.organization[0].responsible.email }}</p>
              </td>
              <td>{{ fnFormatDate(request.requestedDate) }}</td>
              <td>
                <button @click="fnViewOrgRequest(request)" class="action-btn fit-content ml-05 padding-05rem">
                  View Request
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
    <div class="collaboration-section">
      <h2 class="section-title">Dataspace Members</h2>
      <div v-if="members.loading" class="loading-indicator">
        <p>Loading Dataspace Members...</p>
      </div>
      <div v-else-if="members.hasError" class="error-message">
        <h3>Error Loading Data</h3>
        <p>{{ members.error }}</p>
        <button @click="fnLoadMembers" class="retry-btn">Retry</button>
      </div>
      <div v-else-if="members.memberList.length === 0" class="empty-state">
        <p>Dataspace has NO members.</p>
      </div>
      <div v-else class="table-container">
        <table class="section-table">
          <thead>
            <tr>
              <th>Organization</th>
              <th>DID</th>
              <th>Responsible</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="organization in members.memberList" :key="organization.id">
              <td>{{ organization.name }}</td>
              <td>{{ organization.did }}</td>
              <td>
                <p>👤 {{ organization.responsible.name }}</p>
                <p>📧 {{ organization.responsible.email }}</p>
              </td>
              <td>
                <span v-if="organization['dataspaceId'] == myDataspace['id']"> Owner </span>
                <button v-else @click="fnOpenRevoke(organization)" class="action-btn fit-content danger ml-05 padding-05rem">
                  Revoke Membership
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
  <div v-if="selectedRequest" class="modal-overlay">
    <div class="modal-content">
      <div class="modal-header">
        <h3>Membership Request</h3>
        <button @click="selectedRequest = null" class="close-btn">&times;</button>
      </div>

      <div class="modal-body">
        <p class="description">
          <span class="bold">Status:</span> {{ selectedRequest.status }}
        </p>
        <div class="responsible-info">
          <h4>Requested by</h4>
          <p>♻️ {{ selectedRequest.organization[0].name }}</p> <!--👥-->
          <p>👤 {{ selectedRequest.organization[0].responsible.name }}</p>
          <p>📧 {{ selectedRequest.organization[0].responsible.email }}</p>
          <p>📅 {{ fnFormatDate(selectedRequest.requestedDate) }}</p>
        </div>
        <loading-component v-if="loading.request" size="small" :show="loading.request"></loading-component>
        <template v-else>
          <button @click="fnApproveRequest(selectedRequest)" class="action-btn half">
            Approve
          </button>
          <button @click="fnRejectRequest(selectedRequest)" class="action-btn half error">
            Reject
          </button>
        </template >
      </div>
    </div>
  </div>
  <toast-component :show="toast.show" :title="toast.title"
                   :message="toast.message" :severity="toast.severity"
                   @onClose="fnCloseToast">
  </toast-component>

  <div v-if="revoke.open" class="modal-overlay">
    <div class="modal-content">
      <div class="modal-header">
        <h3>Revoke Membership</h3>
        <button @click="fnCloseRevoke" class="close-btn">&times;</button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <p>
            Revoke membership and remove ALL the credentials linked to this dataspace: <span class="bold">{{ myDataspace["name"] }}</span>
          </p>
        </div>
        <div class="form-group margin-top-1rem">
          <loading-component v-if="revoke.loading" size="small" :show="revoke.loading"></loading-component>
          <template v-else>
            <button @click="fnRevokeMembership" class="action-btn half danger">
              Revoke
            </button>
            <button @click="fnCloseRevoke" class="action-btn half" ref="btnClear">
              Cancel
            </button>
          </template>
        </div>
      </div>
    </div>
  </div>

</template>

<script>
  import ToastComponent from "@/components/ToastComponent.vue";
  import LoadingComponent from "@/components/LoadingComponent.vue";

  import Constants from "@/utils/Constants.js";

  import { arrayHasValue, stringHasValue, capitalizeFirstLetter, formatDateToLocale } from '@/utils/Utils';
  import { userService } from "@/services/UserService.js";

  export default {
    emits: ["updateEvent"],
    components: {
      ToastComponent, LoadingComponent
    },
    props: {
      kUser: Object,
    },
    data() {
      return {
        dataspaces: [],
        myDataspace: {
          responsible: {}
        },
        showMyDataspace: false,
        selectedDataspace: undefined,
        selectedRequest: undefined,
        selectedRequestId: undefined,
        selectedCollaboration: undefined,
        currentUser: undefined,
        collaborationList: [],
        toast: {
          show: false,
          title: "",
          message: "",
          severity: ""
        },
        orgRequestList: [],
        organization: {
          loading: false,
          error: false,
        },
        members: {
          selectedOrgId: undefined,
          memberList: [],
          loading: false,
          error: false,
        },
        revoke: {
          open: false,
          organization: undefined,
          loading: false
        },
        loading: { request: false }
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
          console.log("Current User:", this.currentUser);
          if (user && stringHasValue(user["dataspaceId"])) {
            // Load dataspace from API
            this.fnLoadMembershipRequests();
            this.fnLoadDataspace();
          }
        }).catch(error => {
          this.fnShowToast("Unexpected error.", "Error when loading 'User' data.", Constants.ToastValues.DANGER);
          console.error(error);
        });
      },
      async fnLoadDataspaces() {
        this.dataspaces = [];
        // Load custom properties for entity.
        this.$axios.doGet(`${this.$apiBase}/collaboration/dataspaces/available/${this.currentUser["dataspaceId"]}`)
          .then(response => {
            console.log(response);

            if (response && arrayHasValue(response)) {
              response.forEach((item) => {
                if (this.currentUser && item["id"] != this.currentUser["dataspaceId"]) {
                  this.dataspaces.push(item);
                }
              });
            }
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when getting 'available dataspaces'.", Constants.ToastValues.DANGER);
            console.error(error.response);
          });
      },
      async fnLoadMembershipRequests() {
        var url = `${this.$apiBase}/membership-request/list/${Constants.MembershipRequestQuery.DATASPACE}/${this.currentUser["dataspaceId"]}/${Constants.MembershipRequestStatus.REQUESTED}`;
        this.orgRequestList = [];
        console.log("Get from: ", url);
        this.$axios.doGet(url)
          .then(response => {
            //console.log("fnLoadMembershipRequests:", response);
            this.orgRequestList = response;
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when loading the available Dataspaces.", Constants.ToastValues.DANGER);
            console.error(error.response);
          });
      },
      fnLoadDataspace() {
        this.members = {
          memberList: [],
          loading: true,
          hasError: false,
          error: "",
        };

        this.$axios.doGet(`${this.$apiBase}/dataspaces/get/${this.currentUser["dataspaceId"]}`)
          .then(response => {
            console.log("fnLoadDataspace - response:", response);
            this.myDataspace = response;
            this.fnLoadMembers();
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when loading the Dataspaces information.", Constants.ToastValues.DANGER);
            console.error(error.response);
            this.members.loading = false;
            this.members.hasError = true;
            this.members.error = error["response"];
          });
      },
      fnLoadMembers() {

        var url = `${this.$apiBase}/organizations/list`;
        console.log("Get from: ", url);

        this.$axios.doPost(url, this.myDataspace["memberList"])
          .then(response => {
            //console.log("fnLoadMembershipRequests:", response);
            this.members.memberList = response;
            this.members.loading = false;
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when loading the available Dataspaces.", Constants.ToastValues.DANGER);
            console.error(error.response);
            this.members.loading = false;
            this.members.hasError = true;
            this.members.error = error["response"];
          });
      },
      fnSelectDataspace(dataspace) {
        console.log(dataspace);
        this.selectedDataspace = dataspace;
      },
      fnSelectRequest(dataspace) {

        this.selectedRequest = undefined;

        this.$axios.doGet(`${this.$apiBase}/collaboration/request/${this.currentUser["dataspaceId"]}/${dataspace["id"]}`)
          .then(response => {
            console.log("fnSelectRequest", response);

            this.selectedRequest = response;
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when getting 'Collaboration Request'.", Constants.ToastValues.DANGER);
            console.error(error.response);
          });
      },
      fnCapText(text) {
        return capitalizeFirstLetter(text);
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
      },
      fnViewOrgRequest(request) {
        this.selectedRequest = request;
      },
      fnApproveRequest(request) {
        //console.log(request);
        let entity = {
          id: request["id"],
          status: Constants.MembershipRequestStatus.ACCEPTED,
          responseBy: this.currentUser.username
        };
        console.log("fnApproveRequest", entity);
        this.fnMembershipResponse(entity);
      },
      fnRejectRequest(request) {
        //console.log(request);
        let entity = {
          id: request["id"],
          status: Constants.MembershipRequestStatus.REJECTED,
          responseBy: this.currentUser.username
        };

        console.log("fnRejectRequest", entity);
        this.fnMembershipResponse(entity);
      },
      fnMembershipResponse(decision) {
        this.loading.request = true;
        
        var url = `${this.$apiBase}/membership-request/response`;
        var text = decision.status == Constants.MembershipRequestStatus.ACCEPTED ? "approving" : "rejecting";

        this.$axios.doPost(url, decision)
          .then(response => {
            //console.log(response);
            if (response && response["acknowledged"]) {

              this.orgRequestList.splice(this.orgRequestList.findIndex(v => v.id === decision.id), 1);
              this.selectedRequest = undefined;

              console.log("decision.status: ", decision.status);
              if (decision.status == Constants.MembershipRequestStatus.ACCEPTED) {

                this.fnLoadDataspace();
                this.fnShowToast("Membership Approved", "The membership request was APPROVED.", Constants.ToastValues.INFO);
              }
              else //(decision.decision == Constants.MembershipRequestStatus.REJECTED)
              {
                this.fnShowToast(`Membership Rejected`, `The membership request has been REJECTED!`, Constants.ToastValues.WARNING);
              }
            }
            else {
              this.fnShowToast("Unexpected error.", `Error when ${text} membership.`, Constants.ToastValues.DANGER);
            }
            this.loading.request = false;
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", `Error when ${text} membership.`, Constants.ToastValues.DANGER);
            console.log(error);
            this.loading.request = false;
          });
      },
      fnOpenRevoke(organization) {
        if (organization && stringHasValue(organization["id"])) {
          this.revoke.open = true;
          this.revoke.organization = organization;
        }
      },
      fnRevokeMembership() {
        
        this.revoke.loading = true;

        var url = `${this.$apiBase}/dataspaces/revoke-membership/${this.currentUser["dataspaceId"]}`;
        var entity = this.revoke.organization;
        entity["updatedBy"] = this.currentUser.username;

        this.$axios.doPost(url, entity)
          .then(response => {
            console.log(response);
            if (response) {
              this.fnShowToast("Membership Revoked", `The membership of '${entity["name"]}' to '${this.myDataspace["name"]}' was REVOKED.`, Constants.ToastValues.INFO);
              this.fnLoadDataspace();
              this.revoke.open = false;
              this.revoke.organization = undefined;
            }
            else {
              this.fnShowToast("Unexpected error.", `Error when revoking membership.`, Constants.ToastValues.DANGER);
            }
            this.revoke.loading = false;
          })
          .catch(error => {
            this.revoke.loading = false;
            this.fnShowToast("Unexpected error.", `Error when revoking membership.`, Constants.ToastValues.DANGER);
            console.log(error);
          });
      },
      fnError(title, description, error) {
        this.fnShowToast(title, description, Constants.ToastValues.DANGER);
        console.error(error);
      },
      fnFormatDate(timestamp) {
        return formatDateToLocale(timestamp);
      },
      fnCloseRevoke() {
        this.revoke.open = false;
        this.revoke.organization = undefined;
      },
    }
  }
</script>

<style scoped>
    .collaboration-container {
      max-width: 1200px;
      margin: 2rem auto;
      padding: 2rem;
    }

    .section-title {
      color: var(--primary-color);
      text-align: center;
      margin-bottom: 1rem;
      font-size: 2rem;
    }

  .collaboration-section {
    background: #f0f0f0;
    padding: 1.5rem;
    border-radius: 8px;
    margin-bottom: 1rem;
  }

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

    .card-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 1rem;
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
      padding: 0.2rem 0.5rem;
      border-radius: 4px;
    }

    .dataspace-did {
      color: #666;
      font-size: 0.9rem;
      word-break: break-all;
      margin-bottom: 1rem;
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
      max-width: 500px;
      border-radius: 12px;
      padding: 2rem;
      position: relative;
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

    .description {
      color: #666;
      line-height: 1.6;
      margin-bottom: 1rem;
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

    
    .empty-state {
      text-align: center;
      padding: 3rem;
      background: white;
      border-radius: 8px;
      color: #666;
    }

    .success-message {
      margin-top: 2rem;
      padding: 2rem;
      background: #f0faf0;
      border-radius: 8px;
      border: 2px solid var(--success-color);
    }

    .success-title {
      color: var(--success-color);
      margin-bottom: 1.5rem;
      text-align: center;
    }
  .error {
    background: var(--error-bg-color);
  }
    .error:hover {
      background: var(--error-hover-color);
    }

  .credential-json {
    background: #f8f9fa;
    padding: 1rem;
    border-radius: 4px;
    font-size: 0.85rem;
    white-space: pre-wrap;
    word-wrap: break-word;
  }

  .page-title {
    color: var(--primary-color);
    margin-bottom: 1.5rem;
    /*font-size: 1.8rem;*/
    text-align: center;
  }

  .table-container {
    overflow-x: auto;
  }

  .section-table {
    width: 100%;
    background: white;
    border-collapse: collapse;
    margin-top: 1rem;
  }

  .section-table th,
  .section-table td {
    padding: 0.8rem;
    text-align: left;
    border-bottom: 1px solid #eee;
  }

  .section-table th {
    background-color: var(--primary-color);
    color: white;
    font-weight: 500;
  }

  .section-table tr:nth-child(even) {
    background-color: #f9f9f9;
  }

  .section-table tr:hover {
    background-color: #f1f1f1;
  }

  .clickable-row {
    cursor: pointer;
    transition: background-color 0.2s;
  }

  .selected-row {
    background-color: rgba(16, 142, 138, 0.1) !important;
    border-left: 4px solid var(--primary-color);
  }

  @media (max-width: 768px) {
    .collaboration-container {
      padding: 1rem;
    }

    .dataspace-list {
      grid-template-columns: 1fr;
    }
  }
</style>
