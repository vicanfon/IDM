<template>
  <div class="section-container">
    <div class="collaboration-section">
      <h2 class="section-title">Request dataspace peer credentials.</h2>
      <loading-component v-if="loading.page" size="big" :show="loading.page"></loading-component>
      <template v-else>
        <div v-if="dataspaceList.length === 0" class="empty-state">
          <p>No Collaboration with other Dataspaces found.</p>
        </div>
        <table v-else class="data-table">
          <thead>
            <tr>
              <th>Dataspace Name</th>
              <!--<th>Dataspace ID</th>-->
              <th>Dataspace DID</th>
              <th style="text-align:right;">
                <button class="action-btn fit-content padding-05rem" @click="$router.push({ name: 'data-tester' })">
                  Test credentials
                </button>
              </th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="dataspace in dataspaceList"
                :key="dataspace.id"
                class="dataspace-row">
              <td>
                <span class="dataspace-name" @click="fnSelectDataspace(dataspace)">{{ dataspace.name }}</span>
              </td>
              <!--<td>{{ dataspace.id }}</td>-->
              <td>{{ dataspace.did }}</td>
              <td style="text-align:right;">
                <loading-component v-if="loading.credentials[dataspace.id]" size="small" :show="loading.credentials[dataspace.id]"></loading-component>
                <template v-else>
                  <button v-if="!fnHasValue(dataspace.credentialId)" @click="fnRequestCredentials(dataspace)" class="action-btn fit-content padding-05rem">
                    Request Credential
                  </button>
                  <template v-else>
                    <button @click="fnViewCredentials(dataspace)" class="action-btn fit-content padding-05rem">
                      View Credential
                    </button>
                    <button @click="fnOpenRemoveCredential(dataspace)" class="action-btn fit-content danger ml-05 padding-05rem">
                      Remove Credential
                    </button>
                  </template>
                </template>
              </td>
            </tr>
          </tbody>
        </table>
        
      </template>
    </div>

    <div v-if="showDataspace" class="modal-overlay">
      <div class="modal-content">
        <div class="modal-header">
          <h3 v-if="selectedDataspace === undefined">Selected Dataspace</h3>
          <h3 v-else>{{ selectedDataspace["name"] }}</h3>
          <button @click="showDataspace=false" class="close-btn">&times;</button>
        </div>
        <div class="modal-body">
          <loading-component v-if="selectedDataspace === undefined" size="big" :show="loading.properties"></loading-component>
          <template v-else>
            <div class="responsible-info">
              <h4>Responsible Contact</h4>
              <p>👤 {{ selectedDataspace.responsible.name }}</p>
              <p>📧 {{ selectedDataspace.responsible.email }}</p>
            </div>
            <p class="description">
              <span class="bold">DID:</span> {{ selectedDataspace.did }}
            </p>
            <loading-component v-if="loading.properties" size="medium" :show="loading.properties"></loading-component>
            <template v-else>
              <p v-for="(property, index) in selectedDataspace['customProperties']" :key="index"
                 class="description">
                <span v-if="property.htmlControl == 'textarea'"><span class="bold">{{ property.text }}:</span> {{ property.value }}</span>
                <span v-else-if="property.htmlControl == 'select'"><span class="bold">{{ property.text }}:</span> {{ fnSelectText(property.value) }}</span>
                <span v-else-if="property.htmlControl == 'tag-control'"><span class="bold">{{ property.text}}:</span> {{ fnTagText(property.value) }}</span>
                <span v-else><span class="bold">{{ property.text }}:</span> {{ property.value }}</span>
              </p>
            </template>
            <members-table-component :dataspaceId="selectedDataspace.id" @onError="fnShowToast"></members-table-component>
          </template>
        </div>
      </div>
    </div>

  </div>

  <div v-if="removeCredential" class="modal-overlay">
    <div class="modal-content">
      <div class="modal-header">
        <h3>Remove Credential</h3>
        <button @click="removeCredential = undefined" class="close-btn">&times;</button>
      </div>
      <div class="modal-body">
        <p class="description">
          Do you want to remove credential for Dataspace <span class="bold">{{ removeCredential.name }}</span>?
        </p>
        <button @click="fnRemoveCredential" class="action-btn fit-content mr-05 padding-05rem">
          Yes
        </button>
        <button @click="removeCredential = undefined" class="action-btn fit-content danger padding-05rem">
          No
        </button>
      </div>
    </div>
  </div>
  
  <div v-if="credential" class="modal-overlay">
    <div class="modal-content">
      <div class="modal-header">
        <h3>{{ fnGetCredentialType(credential) }}</h3>
        <button @click="credential = null" class="close-btn">&times;</button>
      </div>

      <div class="modal-body">
        <div class="credentials-list">
          <div class="credential-card">
            <div class="credential-header">
              <h4>{{ fnGetCredentialType(credential) }}</h4>
              <span class="credential-state">{{ fnGetCredentialStateLabel(credential.state) }}</span>
            </div>

            <!-- Claims section - always visible -->
            <div v-if="credential.verifiableCredential && credential.verifiableCredential.credential" class="credential-claims">
              <h5>Claims:</h5>
              <div v-for="(subject, subjectIndex) in credential.verifiableCredential.credential.credentialSubject" :key="subjectIndex" class="claims-group">
                <div v-if="subject.membership" class="claims-list">
                  <div v-for="(value, key) in subject.membership" :key="key" class="claim-item">
                    <span class="claim-key">{{ fnFormatClaimKey(key) }}:</span>
                    <span class="claim-value">{{ value }}</span>
                  </div>
                </div>
                <div v-if="subject.claims" class="claims-list">
                  <div v-for="(value, key) in subject.claims" :key="key" class="claim-item">
                    <span class="claim-key">{{ fnFormatClaimKey(key) }}:</span>
                    <span class="claim-value">{{ value }}</span>
                  </div>
                </div>
              </div>
            </div>
            <!-- Technical details accordion -->
            <div class="technical-details-accordion">
              <div class="accordion-header" @click="fnToggleTechnicalDetails()">
                <span>Technical Details</span>
                <span class="toggle-icon">{{ expandedDetails ? '▲' : '▼' }}</span>
              </div>

              <div v-if="expandedDetails" class="credential-details">
                <div class="detail-item">
                  <span class="detail-label">ID:</span>
                  <span class="detail-value">{{ credential.id }}</span>
                </div>

                <div class="detail-item">
                  <span class="detail-label">Issuer:</span>
                  <span class="detail-value">{{ credential.issuerId }}</span>
                </div>

                <div class="detail-item">
                  <span class="detail-label">Holder:</span>
                  <span class="detail-value">{{ credential.holderId }}</span>
                </div>

                <div class="detail-item">
                  <span class="detail-label">Issued:</span>
                  <span class="detail-value">{{ fnFormatDate(credential.timestamp) }}</span>
                </div>
              </div>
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
  import LoadingComponent from "@/components/LoadingComponent.vue";
  import MembersTableComponent from "@/components/MembersTableComponent.vue";

  import Constants from "@/utils/Constants.js";

  import { arrayHasValue, stringHasValue, capitalizeFirstLetter } from '@/utils/Utils';
  import { userService } from "@/services/UserService.js";

  export default {
    emits: ["updateEvent"],
    components: {
      ToastComponent, LoadingComponent, MembersTableComponent
    },
    props: {
      kUser: Object,
    },
    data() {
      return {
        dataspaces: [],
        selectedDataspace: undefined,
        currentUser: undefined,
        organization: {},
        dataspaceList: [],
        credential: undefined,
        expandedDetails: true,
        removeCredential: undefined,
        toast: {
          show: false,
          title: "",
          message: "",
          severity: ""
        },
        customProperties: undefined,
        loading: {
          page: false,
          properties: false,
          members: false,
          credentials: []
        },
        showDataspace: false
      }
    },
    watch: {
      kUser(newValue) {
        if (newValue && newValue["authenticated"]) {
          this.fnLoad();
        }
      },
      showDataspace(value) {
        if (value == false) {
          this.selectedDataspace = null;
        }
      },
    },
    mounted() {
      if (this.kUser && this.kUser["authenticated"]) {
        this.fnLoad();
      }
    },
    methods: {
      async fnLoad() {
        this.loading.page = true;
        // Load dataspace from API
        userService.getUser(this.$apiBase).then(user => {

          this.currentUser = user;
          if (user && stringHasValue(user["organizationId"])) {

            this.$axios.doGet(`${this.$apiBase}/organizations/get/${user["organizationId"]}`)
              .then(response => {
                //console.log(response);
                this.organization = response;
                // Load dataspace from API
                this.fnLoadCollaborations();
              })
              .catch(error => {
                this.fnShowToast("Unexpected error.", "Error when loading the Organization information.", Constants.ToastValues.DANGER);
                console.error(error.response);
                this.loading.page = false;
              });
          }
          else {
            this.fnShowToast("Unexpected error.", "User is not associated with an Organization.", Constants.ToastValues.WARNING);
            this.loading.page = false;
          }
        }).catch(error => {
          this.fnShowToast("Unexpected error.", "Error when loading 'User' data.", Constants.ToastValues.DANGER);
          console.error(error);
          this.loading.page = false;
        });
      },
      async fnLoadCollaborations() {
        this.dataspaceList = [];

        if (this.organization && arrayHasValue(this.organization["dataspaces"])) {

          this.organization["dataspaces"].forEach((dataspace) => {
            //var collaboration = {dataspaceId: dataspace["dataspaceId"], dataspaceList: [] };
            // Load custom properties for entity.
            this.$axios.doGet(`${this.$apiBase}/collaboration/dataspaces/approved/${dataspace["dataspaceId"]}`)
              .then(response => {
                console.log(response);

                if (response && arrayHasValue(response)) {
                  response.forEach((item) => {

                    console.log("Dataspace Collaboration Item: ", item);

                    if (arrayHasValue(this.organization["credentials"])) {
                      this.organization["credentials"].forEach((credential) => {
                        if (credential["dataspaceId"] == item["id"]) {
                          item["credentialId"] = credential["verifiableCredentialId"];
                        }
                      });
                    }
                    if (this.dataspaceList.find(ds => ds["dataspaceId"] == item["dataspaceId"]) == undefined) {
                      item["membershipDataspaceId"] = dataspace["dataspaceId"];
                      this.dataspaceList.push(item);
                    }
                    //collaboration.dataspaceList.push(item);
                  });
                  //this.dataspaceList.push(collaboration);
                }
                this.loading.page = false;
              })
              .catch(error => {
                this.fnShowToast("Unexpected error.", "Error when getting 'approved dataspaces'.", Constants.ToastValues.DANGER);
                console.error(error.response);
                this.loading.page = false;
              });
          });
        }
        else {
          this.loading.page = false;
          this.fnShowToast("Unexpected error.", "The Organization is not associated with a Dataspace.", Constants.ToastValues.WARNING);
        }
      },
      fnSetCustomProperties(dataspace) {
        var props = this.customProperties;
        dataspace.properties = dataspace.properties || {};

        for (let index = 0; index < this.customProperties.length; index++) {
          //console.log(myArray[i]); // Prints: apple, banana, orange
          props[index]["value"] = dataspace.properties[this.customProperties[index].name] ?? "";
        }
        /*this.customProperties.forEach((property, index) => {
          props[index]["value"] = dataspace.properties[property.name] ?? "";
        });*/
        return props;
      },
      async fnSelectDataspace(dataspace) {
        //console.log(dataspace);

        this.loading.properties = true;
        this.showDataspace = true;
        if (this.customProperties == undefined) {

          this.$axios.doGet(this.$apiBase + '/configuration/entity/dataspaces')
            .then(response => {
              //console.log(response);

              if (response && arrayHasValue(response.additionalProperties)) {

                this.customProperties = response.additionalProperties.sort((a, b) => (a.orderIndex ?? 0) - (b.orderIndex ?? 0));

                this.setSelectedDataspace(dataspace);
              }
              this.loading.properties = false;
            })
            .catch(error => {
              this.fnShowToast("Unexpected error.", "Error when getting 'dataspace' configuration.", Constants.ToastValues.DANGER);
              //this.$emit("onError", "Unexpected error.", "Error when getting 'dataspace' configuration.", error);
              console.error(error);
              this.loading.properties = false;
            });
        }
        else {
          this.setSelectedDataspace(dataspace);
          this.loading.properties = false;
        }
      },
      setSelectedDataspace(dataspace) {
        dataspace["customProperties"] = this.fnSetCustomProperties(dataspace);
        //console.log("Custom Properties load", dataspace["customProperties"]);
        dataspace["memberList"] = [];
        this.selectedDataspace = dataspace;
      },
      fnViewCredentials(dataspace) {
        //console.log(dataspace);
        var credentialId;
        var participantId = btoa(this.organization["did"]).toString();

        this.credential = undefined;
        if (arrayHasValue(this.organization.credentials)) {
          for (let i = 0; i < this.organization.credentials.length; i++) {
            if (this.organization.credentials[i]["dataspaceId"] == dataspace["id"]) {
              credentialId = this.organization.credentials[i]["verifiableCredentialId"];
              break;
            }
          }
          var url = `${this.$apiBase}/participants/${participantId}/credential/${credentialId}`;
          //console.log(url);
          this.$axios.doGet(url)
            .then(response => {
              //console.log("fnSelectRequest", response);
              this.credential = response;
            })
            .catch(error => {
              this.fnShowToast("Unexpected error.", "The Credential was NOT found.", Constants.ToastValues.DANGER);
              console.error(error.response);
            });
        }
        else {
          this.fnShowToast("Unexpected error.", "The Credential was NOT found.", Constants.ToastValues.DANGER);
        }
      },
      fnOpenRemoveCredential(dataspace) {
        //console.log(dataspace);
        this.removeCredential = dataspace;
      },
      fnRemoveCredential() {
        var dataspace = this.removeCredential;
        var dataspaceId = dataspace["id"];
        var credentialId;
        this.credential = undefined;
        if (arrayHasValue(this.organization.credentials)) {
          for (let i = 0; i < this.organization.credentials.length; i++) {
            if (this.organization.credentials[i]["dataspaceId"] == dataspaceId) {
              credentialId = this.organization.credentials[i]["verifiableCredentialId"];
              break;
            }
          }
          //console.log("Remove Credential: ", credentialId, participantId);
          var entity = {
            organizationId: this.organization["id"],
            participantDid: this.organization["did"],
            credentialId: credentialId,
            dataspaceId: dataspaceId
          };
          var url = `${this.$apiBase}/participants/credential/remove`;
          //console.log(url);
          this.loading.credentials[dataspaceId] = true;
          this.$axios.doPost(url, entity)
            .then(response => {
              console.log("Delete ", response);
              this.fnShowToast("Credential Removed.", "The Credential was removed successfully!", Constants.ToastValues.WARNING);
              //this.credential = response;
              // Remove the value from the credentials list.
              this.organization["credentials"] = this.organization["credentials"].filter(credential => credential["verifiableCredentialId"] !== credentialId);

              const index = this.dataspaceList.findIndex(item => item.id === dataspaceId);
              this.dataspaceList[index]["credentialId"] = undefined;
              //if (index !== -1) { this.dataspaceList.splice(index, 1); }

              this.removeCredential = undefined;
              this.loading.credentials[dataspaceId] = false;
            })
            .catch(error => {
              this.fnShowToast("Unexpected error.", "The Credential was NOT found.", Constants.ToastValues.DANGER);
              console.error(error.response);
              this.loading.credentials[dataspaceId] = false;
            });

        }
      },
      fnRequestCredentials(dataspace) {
        console.log("Dataspace Selected: ", dataspace);
        //@router.get("/item/{dataspace_own}/{dataspace_remote}")
        var dataspaceId = dataspace["id"];
        this.loading.credentials[dataspaceId] = true;
        this.$axios.doGet(`${this.$apiBase}/collaboration/item/${dataspace["membershipDataspaceId"]}/${dataspaceId}`)
        .then(response => {
          //console.log("fnSelectRequest", response);
          //this.selectedCollaboration = response;
          this.fnIssueCredential(response, dataspaceId);
        })
        .catch(error => {
          this.fnShowToast("Unexpected error.", "Collaboration between Dataspaces NOT found.", Constants.ToastValues.DANGER);
          console.error(error.response);
          this.loading.credentials[dataspaceId] = false;
        });
    },
    async fnIssueCredential(collaboration, dataspaceId) {
      this.success = true;
      try {
        var website = "";

        //console.log("collaboration: ", collaboration);
        var entity = {
          dataspaceName: collaboration.dataspace.name,
          expirationDate: collaboration.expirationDate,
          dataspaceId: collaboration.dataspace.id,
          organizationDid: this.organization["did"],
          organizationId: this.organization["id"],
          organizationName: this.organization["name"],
          fullname: this.organization["responsible"]["name"],
          email: this.organization["responsible"]["email"],
          website: website
        };
        //console.log(entity);
        //alert('Issuing Credentials!');
        this.$axios.doPost(`${this.$apiBase}/issuer/credential/dataspace`, entity)
          .then(response => {
            console.log("Issuing Credentials -", response);
            this.fnShowToast("Credentials Generated.", "The Credentials were successfully created.", Constants.ToastValues.INFO);

            //Object { message: "Success", did: "did:web:192.168.50.231%3A7083:ds2", id: "91f4e07a-4f20-4be4-b8d4-b29eaa49cedf" }
            if (!Array.isArray(this.organization["credentials"])) {
              this.organization["credentials"] = new Array();
            }
            this.organization["credentials"].push({ dataspaceId: collaboration.dataspace.id, verifiableCredentialId: response["id"] });

            const index = this.dataspaceList.findIndex(item => item.id === collaboration.dataspace.id);
            this.dataspaceList[index]["credentialId"] = response["id"];

            // Redirect to other page.
            //this.$router.push({ name: "wallet" });
            this.loading.credentials[dataspaceId] = false;
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error Issuing user 'credentials'.", Constants.ToastValues.DANGER);
            console.error(error.response);
            this.loading.credentials[dataspaceId] = false;
          });

      } catch (error) {
        console.error(error);
        this.fnShowToast("Unexpected error.", "Error Issuing user 'credentials'.", Constants.ToastValues.DANGER);
        this.loading.credentials[dataspaceId] = false;
      }
    },
    fnGetCredentialType(credential) {
      if (credential.verifiableCredential &&
        credential.verifiableCredential.credential &&
        credential.verifiableCredential.credential.type) {
        // Get the last type which is usually the most specific one
        const types = credential.verifiableCredential.credential.type;
        if (Array.isArray(types) && types.length > 1) {
          const specificType = types[types.length - 1];
          // Extract the name from the URI or use the full type
          return specificType.split('#').pop() || specificType.split('/').pop() || specificType;
        }
        return Array.isArray(types) ? types[0] : types;
      }
      return 'Unknown Credential';
    },
    fnGetCredentialStateLabel(state) {
      const states = {
        100: 'Pending',
        200: 'Offered',
        300: 'Requested',
        400: 'Issued',
        500: 'Active',
        600: 'Suspended',
        700: 'Revoked'
      };
      return states[state] || `Unknown (${state})`;
    },
    fnToggleTechnicalDetails() {
      // Toggle the expanded state for this credential's technical details
      // In Vue 3, we can directly set reactive properties
      this.expandedDetails = !this.expandedDetails;
    },
    fnFormatDate(timestamp) {
      if (!timestamp) return 'N/A';
      const date = new Date(timestamp);
      return date.toLocaleString();
    },
    fnGetStateLabel(state) {
      const states = {
        0: 'Inactive',
        1: 'Active',
        2: 'Suspended'
      };
      return states[state] || `Unknown (${state})`;
    },
    fnCapText(text) {
      return capitalizeFirstLetter(text);
    },
    fnHasValue(value) {
      return stringHasValue(value);
    },
    fnArrayHasValue(value) {
      return arrayHasValue(value);
    },
    fnFormatClaimKey(key) {
      // Convert camelCase to Title Case with spaces
      return key
        // Insert a space before all uppercase letters
        .replace(/([A-Z])/g, ' $1')
        // Replace first character to uppercase
        .replace(/^./, str => str.toUpperCase());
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
    fnSelectText(value) {
      if (value) {
        return value["text"];
      }
      return "";
    },
    fnTagText(value) {
      if (arrayHasValue(value)) {
        return value.join(", ");
      }
      return "";
    },
  }
  }
</script>

<style scoped>
    
    .dataspace-list {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 1.5rem;
      list-style: none;
    }

    .dataspace-row {
      background: white;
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
     cursor: pointer;
     text-decoration: underline;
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

  .credential-json {
    background: #f8f9fa;
    padding: 1rem;
    border-radius: 4px;
    font-size: 0.85rem;
    white-space: pre-wrap;
    word-wrap: break-word;
  }
    
  @media (max-width: 768px) {
    .collaboration-container {
      padding: 1rem;
    }

    .dataspace-list {
      grid-template-columns: 1fr;
    }
  }

  .credentials-list {
    padding: 1.5rem;
    max-height: 600px;
    overflow-y: auto;
  }

  .credential-card {
    border: 1px solid #eee;
    border-radius: 6px;
    margin-bottom: 1.5rem;
    overflow: hidden;
  }

  .credential-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: #f5f5f5;
    padding: 0.8rem 1.2rem;
    border-bottom: 1px solid #eee;
  }

    .credential-header h4 {
      margin: 0;
      color: var(--primary-color);
      font-size: 1.1rem;
    }

  .credential-state {
    background-color: var(--secondary-color);
    color: white;
    padding: 0.3rem 0.8rem;
    border-radius: 12px;
    font-size: 0.8rem;
  }

  .credential-details {
    padding: 1.2rem;
    background-color: #fafafa;
  }

  .detail-item {
    margin-bottom: 0.8rem;
    display: flex;
  }

  .detail-label {
    font-weight: 500;
    width: 80px;
    color: #666;
  }

  .detail-value {
    flex: 1;
    word-break: break-all;
  }

  .credential-claims {
    padding: 1.2rem;
    background-color: #ffffff;
  }

    .credential-claims h5 {
      margin: 0 0 0.8rem 0;
      color: var(--primary-color);
    }

  .claims-group {
    margin-bottom: 0.8rem;
  }

  .claims-list {
    background-color: #f9f9f9;
    padding: 0.8rem;
    border-radius: 4px;
    margin-bottom: 0.5rem;
  }

  .technical-details-accordion {
    border-top: 1px solid #eee;
  }

  .accordion-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.8rem 1.2rem;
    background-color: #f5f5f5;
    cursor: pointer;
    font-weight: 500;
    color: var(--primary-color);
    border-bottom: 1px solid #eee;
  }

    .accordion-header:hover {
      background-color: #ebebeb;
    }

  .toggle-icon {
    font-size: 0.8rem;
    color: #666;
  }

  .claim-item {
    margin-bottom: 0.5rem;
    display: flex;
  }

  .claim-key {
    font-weight: 500;
    width: 150px;
    color: #666;
  }

  .claim-value {
    flex: 1;
    word-break: break-all;
  }
  </style>
