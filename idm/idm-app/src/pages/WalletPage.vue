<template>
  <div class="participants-container">
    <h2 class="page-title">Wallet</h2>

    <div v-if="loading" class="loading-indicator">
      <p>Loading participants data...</p>
    </div>

    <div v-else-if="error" class="error-message">
      <h3>Error Loading Data</h3>
      <p>{{ error }}</p>
      <button @click="fetchParticipants" class="retry-btn">Retry</button>
    </div>

    <div v-else class="table-container">
      <table class="participants-table">
        <thead>
          <tr>
            <th>Company ID</th>
            <th>DID</th>
            <th>Roles</th>
            <th>API Token Alias</th>
            <th>Created At</th>
            <th>State</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="participant in participants"
              :key="participant.participantContextId"
              @click="viewCredentials(participant.participantContextId)"
              class="clickable-row"
              :class="{ 'selected-row': selectedParticipantId === participant.participantContextId }">
            <td>{{ participant.participantContextId.split(':').pop() }}</td>
            <td>{{ participant.did }}</td>
            <td>{{ participant.roles.join(', ') || 'None' }}</td>
            <td>{{ participant.apiTokenAlias }}</td>
            <td>{{ formatDate(participant.createdAt) }}</td>
            <td>{{ getStateLabel(participant.state) }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Credentials Panel -->
    <div v-if="selectedParticipantId && !credentialsLoading && !credentialsError" class="credentials-panel">
      <div class="panel-header">
        <h3>Credentials for {{ selectedParticipantId }}</h3>
        <div class="panel-actions">
          <!--<button @click="openRequestCredentialsModal(selectedParticipantId)" class="request-btn">Request credentials</button>-->
          <button @click="closeCredentialsPanel" class="close-btn">×</button>
        </div>
      </div>

      <div v-if="credentials.length === 0" class="no-credentials">
        <p>No credentials found for this participant.</p>
      </div>

      <div v-else class="credentials-list">
        <div v-for="(credential, index) in credentials" :key="index" class="credential-card">
          <div class="credential-header">
            <h4>{{ getCredentialType(credential) }}</h4>
            <span class="credential-state">{{ getCredentialStateLabel(credential.state) }}</span>
          </div>

          <!-- Claims section - always visible -->
          <div v-if="credential.verifiableCredential && credential.verifiableCredential.credential" class="credential-claims">
            <h5>Claims:</h5>
            <div v-for="(subject, subjectIndex) in credential.verifiableCredential.credential.credentialSubject" :key="subjectIndex" class="claims-group">
              <div v-if="subject.membership" class="claims-list">
                <div v-for="(value, key) in subject.membership" :key="key" class="claim-item">
                  <span class="claim-key">{{ formatClaimKey(key) }}:</span>
                  <span class="claim-value">{{ value }}</span>
                </div>
              </div>
              <div v-if="subject.claims" class="claims-list">
                <div v-for="(value, key) in subject.claims" :key="key" class="claim-item">
                  <span class="claim-key">{{ formatClaimKey(key) }}:</span>
                  <span class="claim-value">{{ value }}</span>
                </div>
              </div>
            </div>
          </div>

          <!-- Technical details accordion -->
          <div class="technical-details-accordion">
            <div class="accordion-header" @click="toggleTechnicalDetails(index)">
              <span>Technical Details</span>
              <span class="toggle-icon">{{ expandedDetails[index] ? '▲' : '▼' }}</span>
            </div>

            <div v-if="expandedDetails[index]" class="credential-details">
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
                <span class="detail-value">{{ formatDate(credential.timestamp) }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div v-if="credentialsLoading" class="loading-indicator">
      <p>Loading credentials...</p>
    </div>

    <div v-if="credentialsError" class="error-message">
      <h3>Error Loading Credentials</h3>
      <p>{{ credentialsError }}</p>
      <button @click="viewCredentials(selectedParticipantId)" class="retry-btn">Retry</button>
    </div>

    <!-- Credential Definitions Modal -->
    <div v-if="showCredentialDefinitionsModal" class="modal-overlay">
      <div class="modal-container">
        <div class="modal-header">
          <h3>Available Credential Types</h3>
          <button @click="closeCredentialDefinitionsModal" class="close-btn">×</button>
        </div>

        <div v-if="credentialDefinitionsLoading" class="loading-indicator">
          <p>Loading credential types...</p>
        </div>

        <div v-else-if="credentialDefinitionsError" class="error-message">
          <h3>Error Loading Credential Types</h3>
          <p>{{ credentialDefinitionsError }}</p>
          <button @click="fetchCredentialDefinitions" class="retry-btn">Retry</button>
        </div>

        <div v-else class="credential-definitions-list">
          <div v-if="credentialDefinitions.length === 0" class="no-definitions">
            <p>No credential types available.</p>
          </div>

          <div v-else>
            <div v-for="(definition, index) in credentialDefinitions" :key="index" class="definition-card">
              <div class="definition-header">
                <h4>{{ definition.credentialType }}</h4>
                <span class="definition-id">ID: {{ definition.id }}</span>
              </div>

              <div class="definition-details">
                <div v-if="definition.attestations && definition.attestations.length > 0" class="definition-section">
                  <h5>Attestations:</h5>
                  <ul class="attestation-list">
                    <li v-for="(attestation, attIndex) in definition.attestations" :key="attIndex">
                      {{ attestation }}
                    </li>
                  </ul>
                </div>

                <div v-if="definition.rules && definition.rules.length > 0" class="definition-section">
                  <h5>Rules:</h5>
                  <div v-for="(rule, ruleIndex) in definition.rules" :key="ruleIndex" class="rule-item">
                    <span v-if="rule.type === 'expression' && rule.configuration">
                      {{ formatRuleExpression(rule.configuration) }}
                    </span>
                    <span v-else>{{ rule.type }}</span>
                  </div>
                </div>

                <div v-if="definition.mappings && definition.mappings.length > 0" class="definition-section">
                  <h5>Mappings:</h5>
                  <div v-for="(mapping, mapIndex) in definition.mappings" :key="mapIndex" class="mapping-item">
                    <span class="mapping-input">{{ mapping.input }}</span>
                    <span class="mapping-arrow">→</span>
                    <span class="mapping-output">{{ mapping.output }}</span>
                    <span v-if="mapping.required" class="mapping-required">(Required)</span>
                  </div>
                </div>

                <div class="definition-actions">
                  <button @click="requestCredential(definition.id)" class="request-credential-btn">
                    Request this credential
                  </button>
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

  import { userService } from "@/services/UserService.js";
  import Constants from "@/utils/Constants.js";
  import { stringHasValue, arrayHasValue } from "@/utils/Utils.js";

  export default {
    name: 'ParticipantsPage',
    emits: ["updateEvent"],
    components: {
      ToastComponent
    },
    props: {
      kUser: Object,
    },
    data() {
      return {
        participants: [],
        loading: false,
        error: null,
        selectedParticipantId: null,
        credentials: [],
        credentialsLoading: false,
        credentialsError: null,
        expandedDetails: {},
        showCredentialDefinitionsModal: false,
        credentialDefinitions: [],
        credentialDefinitionsLoading: false,
        credentialDefinitionsError: null,
        organization: {},
        toast: {
          show: false,
          title: "",
          message: "",
          severity: ""
        },
      };
    },
    watch: {
      kUser(newValue) {
        //console.log("kUser:", newValue);
        if (newValue && newValue["authenticated"]) {
          this.fnLoad();
        }
      }
    },
    mounted() {
      console.log("Mounted - this.$apiBase: ",this.$apiBase);
      if (this.kUser && this.kUser["authenticated"]) {
        this.fnLoad();
      }
    },
    methods: {
      fnLoad() {
        userService.getUser(this.$apiBase).then(user => {
          console.log("user:", user);
          this.currentUser = user;

          this.fnLoadOrganization();

        }).catch(error => {
          this.fnShowToast("Unexpected error.", "Error when loading 'User' data.", Constants.ToastValues.DANGER);
          console.error(error);
        });
      },
      async fnLoadOrganization() {

        this.organization = {};
        console.log("fnLoadOrganization");

        if (this.currentUser && stringHasValue(this.currentUser["organizationId"])) {
          // Load dataspace from API
          this.$axios.doGet(`${this.$apiBase}/organizations/get/${this.currentUser["organizationId"]}`)
            .then(response => {
              //console.log(response);
              this.organization = response;
              this.fetchParticipants();
            })
            .catch(error => {
              this.fnShowToast("Unexpected error.", "Error when getting user 'dataspace'.", Constants.ToastValues.DANGER);
              console.error(error.response);
            });
        }
      },
      fetchParticipants() {
        this.loading = true;
        this.error = null;
        var url = `${this.$apiBase}/participants/list`;
        console.log("fetchParticipants - url: ", url);
        // Use the backend proxy endpoint to avoid CORS issues
        this.$axios.doGet(url)
          .then(response => {
            console.log("Participants:", response);
            console.log("organization.did:", this.organization["did"]);
            this.participants = [];
            if (arrayHasValue(response)) {
              response.forEach((item) => {
                //console.log("Participant:", item);
                // Filter out participants that are not in the same organization as the current user
                if (this.organization && stringHasValue(this.organization["did"]) &&
                  item["did"] === this.organization["did"]) {
                  this.participants.push(item);
                }
              });
              //this.participants = response;
            }
            this.loading = false;
          })
          .catch(error => {
            console.error('Error fetching participants:', error);
            this.error = 'Failed to load participants data. Please try again later.';
            this.loading = false;
          });
      },
      viewCredentials(participantId) {
        this.selectedParticipantId = participantId;
        this.credentialsLoading = true;
        this.credentialsError = null;
        this.credentials = [];

        // Fetch credentials for the selected participant
        this.$axios.doGet(this.$apiBase + `/participants/${participantId}/credentials`)
          .then(response => {
            console.log("Credentials:", response);
            this.credentials = [];
            if (arrayHasValue(response)) {
              response.forEach((item) => {
                //console.log("Participant:", item);
                // Filter out participants that are not in the same organization as the current user
                if (participantId === item["participantContextId"]) {
                  this.credentials.push(item);
                }
              });
              //this.credentials = response;
            }
            
            this.credentialsLoading = false;
          })
          .catch(error => {
            console.error(`Error fetching credentials for ${participantId}:`, error);
            this.credentialsError = `Failed to load credentials for ${participantId}. Please try again later.`;
            this.credentialsLoading = false;
          });
      },
      closeCredentialsPanel() {
        this.selectedParticipantId = null;
        this.credentials = [];
        this.credentialsError = null;
        this.expandedDetails = {};
      },
      formatDate(timestamp) {
        if (!timestamp) return 'N/A';
        const date = new Date(timestamp);
        return date.toLocaleString();
      },
      getStateLabel(state) {
        const states = {
          0: 'Inactive',
          1: 'Active',
          2: 'Suspended'
        };
        return states[state] || `Unknown (${state})`;
      },
      getCredentialStateLabel(state) {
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
      getCredentialType(credential) {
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
      formatClaimKey(key) {
        // Convert camelCase to Title Case with spaces
        return key
          // Insert a space before all uppercase letters
          .replace(/([A-Z])/g, ' $1')
          // Replace first character to uppercase
          .replace(/^./, str => str.toUpperCase());
      },

      openRequestCredentialsModal(selectedParticipantId) {
        this.showCredentialDefinitionsModal = true;
        this.fetchCredentialDefinitions(selectedParticipantId);
      },

      closeCredentialDefinitionsModal() {
        this.showCredentialDefinitionsModal = false;
      },

      fetchCredentialDefinitions(selectedParticipantId) {
        this.credentialDefinitionsLoading = true;
        this.credentialDefinitionsError = null;

        // Use the backend proxy endpoint to avoid CORS issues
        // Using POST with an empty object in the body as specified by the API
        this.$axios.doPost(this.$apiBase + '/participants/credential-definitions/' + btoa(selectedParticipantId.toString()), {})
          .then(response => {
            this.credentialDefinitions = response;
            this.credentialDefinitionsLoading = false;
          })
          .catch(error => {
            console.error('Error fetching credential definitions:', error);
            this.credentialDefinitionsError = 'Failed to load credential types. Please try again later.';
            this.credentialDefinitionsLoading = false;
          });
      },

      formatRuleExpression(configuration) {
        if (!configuration) return 'Unknown rule';

        const { claim, operator, value } = configuration;
        const formattedClaim = this.formatClaimKey(claim);

        let formattedOperator = operator;
        switch (operator) {
          case 'eq': formattedOperator = 'equals'; break;
          case 'neq': formattedOperator = 'not equals'; break;
          case 'gt': formattedOperator = 'greater than'; break;
          case 'lt': formattedOperator = 'less than'; break;
          case 'gte': formattedOperator = 'greater than or equal'; break;
          case 'lte': formattedOperator = 'less than or equal'; break;
        }

        return `${formattedClaim} ${formattedOperator} ${value}`;
      },

      requestCredential(definitionId) {
        // Here you would implement the actual credential request logic
        // For now, we'll just show an alert
        alert(`Requesting credential with definition ID: ${definitionId} for participant: ${this.selectedParticipantId}`);
        this.closeCredentialDefinitionsModal();
      },

      toggleTechnicalDetails(index) {
        // Toggle the expanded state for this credential's technical details
        // In Vue 3, we can directly set reactive properties
        this.expandedDetails[index] = !this.expandedDetails[index];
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
  };
</script>

<style scoped>
  .participants-container {
    max-width: 1200px;
    margin: 2rem auto;
    padding: 1.5rem;
    background: #ffffff;
    border-radius: 8px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  }

  .page-title {
    color: var(--primary-color);
    margin-bottom: 1.5rem;
    font-size: 1.8rem;
    text-align: center;
  }

  .loading-indicator, .error-message {
    text-align: center;
    padding: 2rem;
    color: #666;
  }

  .error-message {
    color: #d32f2f;
  }

  .retry-btn {
    background: var(--primary-color);
    color: white;
    border: none;
    padding: 0.5rem 1rem;
    border-radius: 4px;
    cursor: pointer;
    margin-top: 1rem;
  }

    .retry-btn:hover {
      background: var(--secondary-color);
    }

  .table-container {
    overflow-x: auto;
  }

  .participants-table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 1rem;
  }

    .participants-table th,
    .participants-table td {
      padding: 0.8rem;
      text-align: left;
      border-bottom: 1px solid #eee;
    }

    .participants-table th {
      background-color: var(--primary-color);
      color: white;
      font-weight: 500;
    }

    .participants-table tr:nth-child(even) {
      background-color: #f9f9f9;
    }

    .participants-table tr:hover {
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

  /* Credentials Panel Styles */
  .credentials-panel {
    margin-top: 2rem;
    border: 1px solid #eee;
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  }

  .panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: var(--primary-color);
    color: white;
    padding: 0.8rem 1.5rem;
  }

    .panel-header h3 {
      margin: 0;
      font-size: 1.2rem;
    }

  .panel-actions {
    display: flex;
    align-items: center;
  }

  .request-btn {
    background-color: var(--secondary-color);
    color: white;
    border: none;
    border-radius: 4px;
    padding: 0.4rem 0.8rem;
    margin-right: 1rem;
    cursor: pointer;
    font-size: 0.9rem;
    transition: background-color 0.2s;
  }

    .request-btn:hover {
      background-color: #0d7e7a;
    }

  .close-btn {
    background: none;
    border: none;
    color: white;
    font-size: 1.5rem;
    cursor: pointer;
    padding: 0 0.5rem;
  }

  .no-credentials {
    padding: 2rem;
    text-align: center;
    color: #666;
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

  /* Modal Styles */
  .modal-overlay {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background-color: rgba(0, 0, 0, 0.5);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 1000;
  }

  .modal-container {
    background-color: white;
    border-radius: 8px;
    width: 90%;
    max-width: 800px;
    max-height: 90vh;
    overflow-y: auto;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
  }

  .modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: var(--primary-color);
    color: white;
    padding: 0.8rem 1.5rem;
    position: sticky;
    top: 0;
    z-index: 10;
  }

    .modal-header h3 {
      margin: 0;
      font-size: 1.2rem;
    }

  .credential-definitions-list {
    padding: 1.5rem;
  }

  .no-definitions {
    padding: 2rem;
    text-align: center;
    color: #666;
  }

  .definition-card {
    border: 1px solid #eee;
    border-radius: 6px;
    margin-bottom: 1.5rem;
    overflow: hidden;
  }

  .definition-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: #f5f5f5;
    padding: 0.8rem 1.2rem;
    border-bottom: 1px solid #eee;
  }

    .definition-header h4 {
      margin: 0;
      color: var(--primary-color);
      font-size: 1.1rem;
    }

  .definition-id {
    font-size: 0.8rem;
    color: #666;
  }

  .definition-details {
    padding: 1.2rem;
  }

  .definition-section {
    margin-bottom: 1.2rem;
  }

    .definition-section h5 {
      margin: 0 0 0.5rem 0;
      color: var(--primary-color);
      font-size: 0.9rem;
    }

  .attestation-list {
    margin: 0;
    padding-left: 1.5rem;
  }

    .attestation-list li {
      margin-bottom: 0.3rem;
    }

  .rule-item {
    background-color: #f9f9f9;
    padding: 0.5rem 0.8rem;
    border-radius: 4px;
    margin-bottom: 0.5rem;
  }

  .mapping-item {
    display: flex;
    align-items: center;
    margin-bottom: 0.5rem;
    flex-wrap: wrap;
  }

  .mapping-input, .mapping-output {
    background-color: #f9f9f9;
    padding: 0.3rem 0.5rem;
    border-radius: 4px;
  }

  .mapping-arrow {
    margin: 0 0.5rem;
    color: #666;
  }

  .mapping-required {
    margin-left: 0.5rem;
    font-size: 0.8rem;
    color: #d32f2f;
  }

  .definition-actions {
    margin-top: 1.2rem;
    display: flex;
    justify-content: flex-end;
  }

  .request-credential-btn {
    background-color: var(--primary-color);
    color: white;
    border: none;
    padding: 0.5rem 1rem;
    border-radius: 4px;
    cursor: pointer;
    transition: background-color 0.2s;
  }

    .request-credential-btn:hover {
      background-color: var(--secondary-color);
    }
</style>
