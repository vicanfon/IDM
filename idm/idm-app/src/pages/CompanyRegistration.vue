<template>
  <div class="section-container">
    <div v-if="linkedDataspaces.length > 0" class="section-section">
      <div class="section-header" @click="expandDataspaces = !expandDataspaces">
        <h2 class="section-title">Linked Dataspaces</h2>
        <div v-if="linkedDataspaces.length > 0" class="section-state toggle-icon">{{ expandDataspaces ? '▲' : '▼' }}</div>
      </div>
      <div v-if="linkedDataspaces.length === 0" class="empty-state">
        <p>No Requests found.</p>
      </div>
      <div v-if="expandDataspaces && linkedDataspaces.length > 0" class="section-list">
        <ul class="dataspace-list">
          <dataspace-card-component v-for="request in linkedDataspaces"
                                    :key="request.dataspace[0].id" :dataspace="request.dataspace[0]"
                                    @onOpen="fnOpenDataspace"></dataspace-card-component>
        </ul>
      </div>
    </div>
    <div class="section-section">
      <div class="form-container" style="max-width: 1084px">
        <h2 class="form-title">Link Organization to a Dataspace.</h2>
        <loading-component v-if="loading.main" size="big" :show="loading.main" />
        <template v-else>
          <form @submit.prevent="submitForm" class="registration-form">
            <div class="form-grid">
              <p class="description">
                <span class="bold">Organization:</span> {{ form.name }} <!--Get it from User logged in--> <br />
              </p>
              <p class="description">
                <span class="bold">Responsible Name:</span> {{ form.responsible.name }} <!--Get it from User logged in--><br />
              </p>
              <p class="description">
                <span class="bold">Responsible Email:</span> {{ form.responsible.email }} <!--Get it from User logged in--><br />
              </p>
              <p class="description">
                <span v-if="fnHasValue(form.did)"><span class="bold">DID:</span> {{ form.did }}<br /></span>
              </p>
              <!--<p class="description">
              <span v-if="fnHasValue(form.dataspaceId)"><span class="bold">Dataspace:</span> {{ fnDataspaceName(form.dataspaceId) }}</span>
            </p>-->
            </div>
            <div class="form-grid">
              <loading-component v-if="loading.dataspaces" size="medium" :show="loading.dataspaces" />
              <template v-else>
                <div class="form-group">
                  <label class="form-label bold">Dataspace</label>
                  <span v-if="v$.form.dataspaceId.$error" class="text-red-600 text-sm">The Dataspace is required.</span>
                  <select id="datatspaceId" v-model="form.dataspaceId" class="form-input" required @change="fnDataspaceChange">
                    <option v-for="dataspace in connections" :key="dataspace.id" :value="dataspace.id">
                      {{ dataspace.name }}
                    </option>
                  </select>
                </div>
                <div class="form-group"></div>
                <!-- Dataspace Validation method v-if="validationMethod != undefined"  --->
                <company-validation-method v-model="validationData" :validation="v$"
                                           :validationMethod="validationMethod"
                                           :authorityEmail="dataspaceAuthorityEmail"
                                           :dataspaceId="form.dataspaceId" />
              </template>
              <!--Here we will put additiona values--->
              <div v-for="(property, index) in entityProperties" :key="index" class="form-group">
                <label class="form-label">{{ property.text }}</label>
                <textarea v-if="property.htmlControl=='textarea'" v-model="property.value" class="form-input" rows="3"></textarea>
                <input v-if="property.htmlControl=='input-email'" v-model="property.value" type="email" class="form-input" />
                <input v-if="property.htmlControl=='input-text'" v-model="property.value" type="text" class="form-input" />
              </div>
            </div>
            <button type="button" class="submit-btn" @click="fnSaveCompany">Validate Dataspace Membership</button>
            <!--<div v-if="!canRequest && !fnHasValue(form.dataspaceId)" class="status requested"> Waiting for Validation...</div>-->
            <button type="button" class="secondary-btn" @click="fnBack">Back</button>
          </form>
        </template>
      </div>
    </div>
    <div v-if="requestList.length > 0" class="section-section">
      <div class="section-header" @click="fnToggleRequestsHistory">
        <h2 class="section-title">Dataspace Requests History</h2>
        <div v-if="requestList.length > 0" class="section-state toggle-icon">{{ expandDetails ? '▲' : '▼' }}</div>
      </div>
      <div v-if="requestList.length === 0" class="empty-state">
        <p>No Requests found.</p>
      </div>
      <div v-if="expandDetails && requestList.length > 0" class="section-list">
        <div v-for="request in requestList"
             :key="request.id"
             class="section-card">
          <div class="card-header">
            <h3 class="section-id">Request ID: {{ request.id }}</h3>
            <span class="status" :class="request.status.toLowerCase()">{{ request.status }}</span>
          </div>
          <div class="section-details">
            <div class="detail-group">
              <label>Dataspace:</label>
              <p>{{ request.dataspace[0].name }}</p>
            </div>
            <div class="detail-group">
              <label>Requested Date:</label>
              <p>{{ fnFormatDate(request.requestedDate) }}</p>
            </div>
            <div class="detail-group">
              <label>Response Date</label>
              <p>{{ fnFormatDate(request.responseDate) }}</p>
            </div>
            <div v-if="request.status==membershipRequestStatus.REJECTED" class="detail-group">
              <label>Reject reason</label>
              <p>{{ request.rejectReason }}</p>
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
  <step-progress-modal-component :visible="progressModel.show" :title="progressModel.title"
                                 :statuses="progressModel.statusList"
                                 @onClose="fnCloseStepProgress" />
  <dataspace-read-only-component :isOpen="showDataspace" :dataspace="selectedDataspace" :currentUser="currentUser"
                                 @onClose="showDataspace = false" @onError="fnShowToast" />
</template>

<script>

  import useVuelidate from '@vuelidate/core';
  import { required, requiredIf } from '@vuelidate/validators';

  import { userService } from "@/services/UserService.js";
  import { arrayHasValue, stringHasValue, formatDateToLocale, findProperty } from "@/utils/Utils.js";
  import { localStorageService } from "@/services/LocalStorageService.js";

  import Constants from "@/utils/Constants.js";
  import ToastComponent from "@/components/ToastComponent.vue";
  import CompanyValidationMethod from "@/components/CompanyValidationMethod.vue";
  import LoadingComponent from "@/components/LoadingComponent.vue";
  import DataspaceReadOnlyComponent from "@/components/DataspaceReadOnlyComponent.vue";
  import DataspaceCardComponent from "@/components/DataspaceCardComponent.vue";
  import StepProgressModalComponent from "@/components/StepProgressModalComponent.vue";

  export default {
    emits: ["updateEvent"],
    components: {
      ToastComponent,
      CompanyValidationMethod,
      StepProgressModalComponent,
      DataspaceReadOnlyComponent,
      DataspaceCardComponent,
      LoadingComponent
    },
    setup() {
      return { v$: useVuelidate() };
    },
    props: {
      kUser: Object,
    },
    data() {
      return {
        loading: { main: false, dataspaces: false },
        form: {
          id: undefined,
          dataspaceId: undefined,
          name: '',
          did: '',
          responsible: {
            name: '',
            email: ''
          }
        },
        connections: [],
        success: false,
        currentUser: {},
        showDataspace: false,
        selectedDataspace: undefined,
        dataspace: undefined,
        dataspaceAuthorityEmail: undefined,
        toast: {
          show: false,
          title: "",
          message: "",
          severity: ""
        },
        entityProperties: [],
        requestList: [],
        linkedDataspaces: [],
        expandDetails: false,
        expandDataspaces: false,
        canRequest: true,
        showValidationModal: false,
        progressModel: {
          show: false,
          statusList: [
            { status: Constants.StepProgressStatus.PENDING, tooltip: "" },
            { status: Constants.StepProgressStatus.PENDING, tooltip: "" },
            { status: Constants.StepProgressStatus.PENDING, tooltip: "" }
          ],
        },
        validationMethod: undefined,
        validationData: {
          authorityEmail: '', // Will be populated with dataspace admin email
          datToken: '',
          dapsIssuer: 'http://localhost/auth', // Default value from validate_dat.py
          did: '',
          keycloakUrl: '',
          keycloakRealm: '',
          keycloakClientId: ''
        },
        //windowVal: undefined, // Will hold the reference to the Keycloak validation window
        timeoutId: undefined,
        iframe: { visible: false },
        validationMethods: Constants.DataspaceValidationMethods,
        membershipRequestStatus: Constants.MembershipRequestStatus

      }
    },
    watch: {
      kUser(newValue) {
        console.log("kUser:", newValue);
        if (newValue && newValue["authenticated"]) {
          this.fnLoad();
        }
      },
      'form.dataspaceId': function (newValue) {
        if (newValue) {
          this.fnUpdateAuthorityEmail(newValue);
        }
      }
    },
    validations() {
      return {
        form: {
          dataspaceId: { required },
        },
        validationMethod: { required },
        validationData: {
          did: { requiredIf: requiredIf(() => { return this.validationMethod == this.validationMethods.DID.value; }) },
          datToken: { requiredIf: requiredIf(() => { return this.validationMethod == this.validationMethods.DAPS.value; }) },
          //keycloakPassword: { requiredIf: requiredIf(() => { return this.validationMethod == this.validationMethods.KEYCLOAK.value; }) },
          //keycloakUser: { requiredIf: requiredIf(() => { return this.validationMethod == this.validationMethods.KEYCLOAK.value; }) },
        }
      };
    },
    mounted() {
      if (this.kUser && this.kUser["authenticated"]) {
        this.fnLoad();
      }
    },
    methods: {
      fnLoad() {
        console.log("fnLoad");
        this.loading.main = true;

        userService.getUser(this.$apiBase).then(user => {
          //console.log("user:", user);
          this.currentUser = user;
          this.fnLoadDataspaces();
          if (this.currentUser && stringHasValue(this.currentUser["organizationId"])) {
            this.fnLoadOrganization(this.currentUser["organizationId"]);
            this.fnLoadRequests(Constants.MembershipRequestQuery.ORGANIZATION, this.currentUser["organizationId"]);
          }
          else {
            this.form.responsible.name = `${this.currentUser["firstName"]} ${this.currentUser["lastName"]}`;
            this.form.responsible.email = this.currentUser["email"];

            //console.log(this.kUser);
            if (arrayHasValue(this.kUser["tokenParsed"]["organization"])) {
              this.form.name = this.kUser["tokenParsed"]["organization"][0];
            }

            this.fnLoadCustomProperties();

            // TODO: We need to validate that there is a request from the user linked to this organization.
            this.fnLoadRequests(Constants.MembershipRequestQuery.USER, this.currentUser["username"]);
          }
          this.loading.main = false;
        }).catch(error => {
          this.loading.main = false;
          this.fnShowToast("Unexpected error.", "Error when loading 'User' data.", Constants.ToastValues.DANGER);
          console.error(error);
        });
      },
      saveValidationMethod() {
        if (this.validationMethod) {
          this.showValidationModal = false;
          this.v$.validationMethod.$touch();
        }
      },
      fnLoadDataspaces() {
        // Load dataspace from API
        this.loading.dataspaces = true;
        this.$axios.doGet(this.$apiBase + '/dataspaces/list')
          .then(response => {
            //console.log(response);
            this.connections = response;
            // If a dataspace is selected, update the authority email
            //if (this.form.dataspaceId) {
            //  this.fnUpdateAuthorityEmail(this.form.dataspaceId);
            //}
            this.loading.dataspaces = false;
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when loading the available Dataspaces.", Constants.ToastValues.DANGER);
            console.error(error.response);
            this.loading.dataspaces = false;
          });
      },
      fnUpdateAuthorityEmail(dataspaceId) {
        // Find the selected dataspace
        const selectedDataspace = this.connections.find(ds => ds.id === dataspaceId);
        if (selectedDataspace && selectedDataspace.adminEmail) {
          this.validationData.authorityEmail = selectedDataspace.adminEmail;
        } else {
          // If no admin email is available, use a default or placeholder
          this.validationData.authorityEmail = 'dataspace-admin@example.com';
        }
      },
      fnOpenDataspace(dataspace) {
        this.selectedDataspace = dataspace;
        this.showDataspace = true;
      },
      // Add these methods to your methods section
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
      fnDataspaceName(dataspaceId) {
        if (!dataspaceId || !this.connections || this.connections.length === 0) {
          return '';
        }
        const dataspace = this.connections.find(ds => ds.id === dataspaceId);
        return dataspace ? dataspace.name : '';
      },
      fnDataspaceChange() {
        const dataspace = this.connections.find(ds => ds.id === this.form.dataspaceId);
        //console.log(this.form.dataspaceId, dataspace)
        this.validationMethod = undefined;
        this.dataspaceAuthorityEmail = undefined;
        if (dataspace) {
          if (dataspace["validationMethod"] == undefined) {
            dataspace["validationMethod"] = {
              validationMethod: undefined,
              validationData: undefined
            };
          }

          this.validationMethod = dataspace.validationMethod["validationMethod"];
          if (dataspace["validationMethod"]["validationData"] != undefined) {
            this.dataspaceAuthorityEmail = dataspace.validationMethod.validationData["authorityEmail"];
          }

          this.dataspace = dataspace;
        }
      },
      fnLoadOrganization(orgId) {
        this.$axios.doGet(`${this.$apiBase}/organizations/get/${orgId}`)
          .then(response => {
            //console.log(response);
            this.form = response;
            // Ensure validationMethod and validationData are initialized if not present
            if (!this.validationData) {
              this.validationData = {
                authorityEmail: '',
                datToken: '',
                dapsIssuer: 'http://localhost/auth',
                did: '',
                keycloakUrl: '',
                keycloakRealm: '',
                keycloakClientId: ''
              };
            }
            this.fnLoadCustomProperties();
            this.fnDataspaceChange();
            // Update authority email if dataspace is selected
            //if (this.form.dataspaceId) {
            //  this.fnUpdateAuthorityEmail(this.form.dataspaceId);
            //}
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when loading the Organization information.", Constants.ToastValues.DANGER);
            console.error(error.response);
          });
      },
      fnLoadRequests(queryType, entityId) {
        this.requestList = [];
        this.linkedDataspaces = [];
        //this.$axios.doGet(`${this.$apiBase}/membership-request/list/${Constants.MembershipRequestQuery.ORGANIZATION}/${this.currentUser["organizationId"]}/ALL`)
        let url = `${this.$apiBase}/membership-request/list/${queryType}/${entityId}/ALL`;
        //console.log("URL:", url);
        this.$axios.doGet(url)
          .then(response => {
            //console.log("fnLoadRequests:", response);
            this.requestList = response;
            if (arrayHasValue(response)) {
              this.requestList.forEach((request) => {
                //console.log("Membership Request", request);
                this.canRequest = this.canRequest && this.membershipRequestStatus.REJECTED == request["status"];
                if (this.membershipRequestStatus.REJECTED != request["status"] &&
                  this.membershipRequestStatus.REVOKED != request["status"]) {
                  this.connections = this.connections.filter(ds => ds.id != request["dataspaceId"]);
                  if (request["status"] == this.membershipRequestStatus.ACCEPTED) {
                    this.linkedDataspaces.push(request);
                  }
                }
              });
            }
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when loading the available Dataspaces.", Constants.ToastValues.DANGER);
            console.error(error.response);
          });
      },
      fnUpdate(event) {
        this.fnSubmitForm(event, true);
      },
      fnLinkToDataspace() {
        // Adding Validation Log Record
        this.progressModel.statusList[2]["status"] = Constants.StepProgressStatus.WORKING;
        this.progressModel.title = "Generating Credentials...";

        var data = {
          "organizationId": this.form.id,
          "requestedBy": this.currentUser["username"],
          "dataspaceId": this.form.dataspaceId,
          "responseBy": this.validationMethod + "-authentication"
        }
        //console.log(data);

        var url = `${this.$apiBase}/membership-request/validated`;
        this.$axios.doPost(url, data)
          .then(response => {
            console.log(response);
            this.progressModel.statusList[2]["status"] = Constants.StepProgressStatus.FINISHED;
            this.progressModel.statusList[2]["tooltip"] = "Credentials Generated";
            this.progressModel.title = "Dataspace linked and credentials generated.";
            this.fnShowToast("Credentials Generated.", "The user has been validated and the credentials generated.", Constants.ToastValues.INFO);
            this.fnLoad();
            this.v$.$reset();
          })
          .catch(error => {
            console.log(error);
            this.fnShowToast("Unexpected error.", "Error when requesting dataspace membership.", Constants.ToastValues.DANGER);
            this.fnUpdateProgressStatus(2, Constants.StepProgressStatus.ERROR, "Error when generating credentials.", "Unexpected error.");
          });
      },
      fnCloseStepProgress() {
        this.progressModel.show = false;
        this.progressModel.statusList = [
          { status: Constants.StepProgressStatus.PENDING, tooltip: "" },
          { status: Constants.StepProgressStatus.PENDING, tooltip: "" },
          { status: Constants.StepProgressStatus.PENDING, tooltip: "" }
        ];
        clearTimeout(this.timeoutId);
      },
      fnSaveCompany() {
        this.v$.$validate()
          .then((result) => {
            //console.log("Validate result: ", result);
            // Form is valid, proceed with submission
            if (result) {
              this.progressModel.statusList = [
                { status: Constants.StepProgressStatus.PENDING, tooltip: "" },
                { status: Constants.StepProgressStatus.PENDING, tooltip: "" },
                { status: Constants.StepProgressStatus.PENDING, tooltip: "" }
              ];
              this.progressModel.show = true;
              this.progressModel.statusList[0]["status"] = Constants.StepProgressStatus.WORKING;
              this.progressModel.title = "Updating Organization data...";

              let entity = this.fnGetEntity();
              entity["dataspaceId"] = undefined;

              var update = stringHasValue(this.form.id);
              var url = `${this.$apiBase}/organizations/save`;

              // console.log(update, url);
              this.$axios.doPost(url, entity)
                .then(response => {
                  //console.log(response);
                  this.progressModel.statusList[0]["status"] = Constants.StepProgressStatus.FINISHED;
                  this.progressModel.statusList[0]["tooltip"] = "Save successful";

                  if (!update) {
                    this.form.id = response.insertedId;
                    this.form.did = response.did;
                  }
                  this.fnValidateMethod();
                })
                .catch(error => {
                  this.fnShowToast("Unexpected error.", "Error when saving company information.", Constants.ToastValues.DANGER);
                  this.fnUpdateProgressStatus(0, Constants.StepProgressStatus.ERROR, "Error when Updating Organization data.", "Unexpected error.");
                  console.error(error);
                });
            }
            else {
              console.log(this.v$.$errors);
            }
          })
          .catch(error => {
            console.error(error);
            this.fnShowToast("Unexpected error.", "Error when Updating Organization data.", Constants.ToastValues.DANGER);
            this.fnUpdateProgressStatus(0, Constants.StepProgressStatus.ERROR, "Error when Updating Organization data.", "Unexpected error.");
            //this.progressModel.statusList[0]["tooltip"] = "error";
          });
      },
      fnValidateMethod() {

        this.progressModel.statusList[1]["status"] = Constants.StepProgressStatus.WORKING;
        this.progressModel.title = "Validating Organization...";

        if (this.validationMethod == this.validationMethods.DAPS.value) {
          this.fnValidateDaps();
        }
        else if (this.validationMethod == this.validationMethods.KEYCLOAK.value) {
          this.fnValidateKeycloak();
        }
        else if (this.validationMethod == this.validationMethods.AZURE_AD_B2C.value) {
          this.fnValidateAzure();
        }
        else if (this.validationMethod == this.validationMethods.DATASPACE_AUTHORITY.value) {
          this.fnValidateEmail();
        }
        else if (this.validationMethod == this.validationMethods.DID.value) {
          this.fnValidateDID();
        }
        else {
          console.log("validationMethod: ", this.validationMethod, "validationMethods.DID.value: ", this.validationMethods.DID.value);
          //this.progressModel.show = false;
          this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Validation Method not implemented yet...", "Validation Method not implemented yet...");
          //this.progressModel.statusList[1]["status"] = Constants.StepProgressStatus.ERROR;
          //this.progressModel.title = "Validation Method not implemented yet...";
        }
      },
      fnUpdateProgressStatus(index, status, tooltip, title) {
        this.progressModel.title = title;
        this.progressModel.statusList[index]["status"] = status;
        this.progressModel.statusList[index]["tooltip"] = tooltip;

        ///this.fnShowToast(title, tooltip, toastStatus);
      },
      fnKeycloakValidation(event) {

        // Do we trust the sender of this message? (might be different from what we originally opened, for example).
        //console.log(event);
        // console.log(event.origin, this.windowVal.location.origin);
        try {

          if (event.origin !== window.location.origin)
          //if (event.source !== this.windowVal)
          {
            this.fnShowToast("Unexpected error.", "Error when validating keycloak user.", Constants.ToastValues.DANGER);
            this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Invalid child window event.", "Error when validating Keycloak user.");

            return;
          }
          clearTimeout(this.timeoutId);

          var keycloakToken = localStorageService.getValue(Constants.KeycloakValidationValues.TOKEN);
          // console.log(keycloakToken);
          var keycloakRefreshToken = localStorageService.getValue(Constants.KeycloakValidationValues.REFRESH_TOKEN);
          // console.log(keycloakRefreshToken);
          var validateResult = event.data;
          // console.log(validateResult);

          //Remove the event listener
          window.removeEventListener("message", this.fnKeycloakValidation)

          //TODO: Check if the keycloak user is valid.
          if (validateResult == Constants.ResultStatus.SUCCESS) {

            var url = `${this.$apiBase}/organizations/validate/keycloak`;

            // Flow: First, validate the customer.
            var data = {
              dataspaceId: this.form.dataspaceId,
              organizationId: this.form.id,
              //keycloakUser: this.validationData["keycloakUser"],
              //keycloakPassword: this.validationData["keycloakPassword"],
              keycloakToken: keycloakToken,
              keycloakRefreshToken: keycloakRefreshToken,
              updatedBy: this.currentUser["username"]
            };

            this.$axios.doPost(url, data)
              .then(response => {
                console.log(response);

                this.progressModel.statusList[1]["status"] = Constants.StepProgressStatus.FINISHED;
                this.progressModel.statusList[1]["tooltip"] = "Validation Successful.";
                // Linking to dataspace...
                this.fnLinkToDataspace();
                return;
              })
              .catch(error => {
                var desc = findProperty(error, "error_description") ?? "Unexpected Error.";

                this.fnShowToast("Validation error.", "Error when validating user membership.", Constants.ToastValues.DANGER);
                this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, desc, "Error when updating validation method.");
                console.error(error);
              });
          }
          else {
            this.fnShowToast("Invalid User.", "Error when validating dataspace membership.", Constants.ToastValues.DANGER);
            this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Error when validating Keycloak user.", "Invalid user.");
          }
        }
        catch (error) {
          this.fnShowToast("Unexpected error.", "Error when validating Keycloak user.", Constants.ToastValues.DANGER);
          this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Error when validating Keycloak user.", "Unexpected Error.");
          console.error(error);
        }
        this.fnClearKcValues();
      },
      // Validation flow: Validate keycloak user using realm provided by dataspace.
      fnValidateKeycloak() {
        //console.log("fnValidateKeycloak: ", this.dataspace);
        var validationData = this.dataspace.validationMethod["validationData"];
        if (validationData != undefined) {
          localStorageService.setValue(Constants.KeycloakValidationValues.URL, validationData["keycloakUrl"]);
          localStorageService.setValue(Constants.KeycloakValidationValues.REALM, validationData["keycloakRealm"]);
          localStorageService.setValue(Constants.KeycloakValidationValues.CLIENT_ID, validationData["keycloakClientId"]);

          // Opens the resolved URL in a new tab
          //this.windowVal =
          window.open("/idm/KeycloakValidationWindow.htm", '_blank', "fullscreen=no,height=500,width=500,location=no,menubar=no,resizable=no,scrollbars=no,status=yes,titlebar=no,toolbar=no");
          //this.iframe.visible = true;
          //this.iframe.src = "/idm/KeycloakValidationWindow.htm";
          window.addEventListener("message", this.fnKeycloakValidation, false);

          //TODO: Setting an interval to check if the window is closed. or if the user has logged in. After 3 minutes, close the window.
          this.timeoutId = setTimeout(() => { this.fnKcTimeout(); }, 180000); // 3 minutes
          //this.intervalId = setTimeout(() => { this.fnKcChkValidation(); }, 3000); // 3 seconds

        }
        else {
          this.fnShowToast("Validation Error.", "The Dataspace does not have Keycloak validation method configured.", Constants.ToastValues.DANGER);
          this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Error when validating Keycloak user.",
            "The Dataspace does not <br /> have Keycloak validation < br /> method configured.");
        }
      },
      fnClearKcValues() {
        localStorageService.removeValue(Constants.KeycloakValidationValues.URL);
        localStorageService.removeValue(Constants.KeycloakValidationValues.REALM);
        localStorageService.removeValue(Constants.KeycloakValidationValues.CLIENT_ID);
      },
      fnKcTimeout() {
        //if (this.windowVal && !this.windowVal.closed) {
        this.fnShowToast("Validation Timeout.", "The Keycloak validation process has timed out.", Constants.ToastValues.WARNING);
        this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Keycloak validation timed out.", "The Keycloak validation process has timed out.");
        window.removeEventListener("message", this.fnKeycloakValidation);

        //try {
        //  //Remove the event listener

        //  this.windowVal.close();
        //}
        //catch (error) {
        //  console.warn("Error closing Keycloak validation window:", error);
        //}
        this.fnClearKcValues();
      },
      fnKcChkValidation() {
        //alert("Keycloak Check validation.");
        try {
          if (this.windowVal != undefined) {
            this.intervalId = setTimeout(() => { this.fnKcChkValidation(); }, 3000); // 3 seconds
            return;
          }
        } catch (error) {
          console.warn("Error checking Keycloak validation window:", error);
          this.intervalId = setTimeout(() => { this.fnKcChkValidation(); }, 3000); // 3 seconds
        }
      },
      fnValidateAzure() {
        var validationData = this.dataspace.validationMethod["validationData"];
        if (validationData != undefined) {
          localStorageService.setValue(Constants.AzureValidationValues.API_ID, validationData["azureApiId"]);
          localStorageService.setValue(Constants.AzureValidationValues.FLOW_NAME, validationData["azureFlowName"]);
          localStorageService.setValue(Constants.AzureValidationValues.CLIENT_ID, validationData["azureClienId"]);

          // Opens the resolved URL in a new tab
          //this.windowVal =
          window.open("/idm/AzureMsalValidationWindow.htm", '_blank', "fullscreen=no,height=500,width=500,location=no,menubar=no,resizable=no,scrollbars=no,status=yes,titlebar=no,toolbar=no");
          //this.iframe.visible = true;
          //this.iframe.src = "/idm/KeycloakValidationWindow.htm";
          window.addEventListener("message", this.fnAzureValidation, false);

          //TODO: Setting an interval to check if the window is closed. or if the user has logged in. After 3 minutes, close the window.
          this.timeoutId = setTimeout(() => { this.fnAzureTimeout(); }, 180000); // 3 minutes
          //this.intervalId = setTimeout(() => { this.fnKcChkValidation(); }, 3000); // 3 seconds

        }
        else {
          this.fnShowToast("Validation Error.", "The Dataspace does not have Azure validation method configured.", Constants.ToastValues.DANGER);
          this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Error when validating Azure user.",
            "The Dataspace does not <br /> have Azure validation < br /> method configured.");
        }
      },
      fnAzureValidation(event) {
        // Do we trust the sender of this message? (might be different from what we originally opened, for example).
        // console.log(event.origin, this.windowVal.location.origin);
        try {

          if (event.origin !== window.location.origin) {
            this.fnShowToast("Unexpected error.", "Error when validating Azure user.", Constants.ToastValues.DANGER);
            this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Invalid child window event.", "Error when validating Azure user.");

            return;
          }
          clearTimeout(this.timeoutId);

          var azureToken = localStorageService.getValue(Constants.AzureValidationValues.TOKEN);
          // console.log(keycloakToken);
          // var keycloakRefreshToken = localStorageService.getValue(Constants.AzureValidationValues.REFRESH_TOKEN);
          // console.log(keycloakRefreshToken);
          var validateResult = event.data;
          // console.log(validateResult);

          //Remove the event listener
          window.removeEventListener("message", this.fnAzureValidation);

          //TODO: Check if the Azure user is valid.
          if (validateResult == Constants.ResultStatus.SUCCESS) {

            var url = `${this.$apiBase}/organizations/validate/azure`;

            // Flow: First, validate the customer.
            var data = {
              dataspaceId: this.form.dataspaceId,
              organizationId: this.form.id,
              azureToken: azureToken,
              updatedBy: this.currentUser["username"]
            };

            this.$axios.doPost(url, data)
              .then(response => {
                console.log(response);

                this.progressModel.statusList[1]["status"] = Constants.StepProgressStatus.FINISHED;
                this.progressModel.statusList[1]["tooltip"] = "Validation Successful.";
                // Linking to dataspace...
                this.fnLinkToDataspace();
                return;
              })
              .catch(error => {
                var desc = findProperty(error, "error_description") ?? "Unexpected Error.";

                this.fnShowToast("Validation error.", "Error when validating user membership.", Constants.ToastValues.DANGER);
                this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, desc, "Error when updating validation method.");
                console.error(error);
              });
          }
          else {
            this.fnShowToast("Invalid User.", "Error when validating dataspace membership.", Constants.ToastValues.DANGER);
            this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Error when validating Azure user.", "Invalid user.");
          }
        }
        catch (error) {
          this.fnShowToast("Unexpected error.", "Error when validating Azure user.", Constants.ToastValues.DANGER);
          this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Error when validating Azure user.", "Unexpected Error.");
          console.error(error);
        }
        this.fnClearAzureValues();
      },
      fnAzureTimeout() {
        this.fnShowToast("Validation Timeout.", "The Azure validation process has timed out.", Constants.ToastValues.WARNING);
        this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Azure validation timed out.", "The Azure validation process has timed out.");
        window.removeEventListener("message", this.fnfnAzureValidation);
        this.fnClearAzureValues();
      },
      fnClearAzureValues() {
        localStorageService.removeValue(Constants.AzureValidationValues.API_ID);
        localStorageService.removeValue(Constants.AzureValidationValues.FLOW_NAME);
        localStorageService.removeValue(Constants.AzureValidationValues.CLIENT_ID);
      },
      fnValidateDaps() {
        //let entity = this.fnGetEntity();
        var url = `${this.$apiBase}/organizations/validate/daps`;

        // Flow: First, validate the customer.
        var data = {
          dataspaceId: this.form.dataspaceId,
          organizationId: this.form.id,
          dapsToken: this.validationData["datToken"],
          updatedBy: this.currentUser["username"]
        };
        // console.log("Call URL", url);
        this.$axios.doPost(url, data)
          .then(response => {
            console.log(response);
            if (Constants.VALID_RESPONSE_CODES.includes(response["status_code"])) {
              this.progressModel.statusList[1]["status"] = Constants.StepProgressStatus.FINISHED;
              this.progressModel.statusList[1]["tooltip"] = "Validation Successful";
              // Update Organization data.
              this.fnLinkToDataspace();
            }
            else {
              this.fnShowToast("Validation Error.", "Error when validating  dataspace membership.", Constants.ToastValues.DANGER);

              this.progressModel.title = "Error when validating method.";
              this.progressModel.statusList[1]["status"] = Constants.StepProgressStatus.ERROR;
              this.progressModel.statusList[1]["tooltip"] = "Validation Error";

              if (response["status_code"] == Constants.HTML_NOT_FOUND_CODE) {
                this.progressModel.statusList[1]["tooltip"] = "User not found.";
              }

              if (response && response["content"]) {
                var desc = findProperty(response["content"], "error_description");
                if (desc !== undefined) {
                  this.progressModel.statusList[1]["tooltip"] = JSON.parse(response["content"])["error_description"];
                }
              }
            }
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when validating dataspace membership.", Constants.ToastValues.DANGER);
            this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Error when validating DAPS method.", "Unexpected Error.");
            console.error(error);
          });
      },
      fnValidateEmail() {
        // Remove the last step.
        // this.progressModel.statusList.pop();

        //Insert Request Membership
        let requestUrl = `${this.$apiBase}/membership-request/request`;
        let requestEntity = {
          organizationId: this.form.id,
          requestedBy: this.currentUser["username"],
          dataspaceId: this.form.dataspaceId,
        };
        this.$axios.doPost(requestUrl, requestEntity)
          .then(response => {
            this.progressModel.statusList[1]["status"] = Constants.StepProgressStatus.FINISHED;
            this.progressModel.statusList[1]["tooltip"] = "Membership request sent <br /> to Dataspace owner.";
            this.progressModel.statusList[2]["tooltip"] = "Waiting for Dataspace <br /> owner approval.";
            this.progressModel.title = "Waiting for Dataspace owner approval...";

            console.log("Request to the Dataspace response:", response);
            this.fnShowToast("Request Successful.", "The Membership Request has been sent to the Dataspace owner.", Constants.ToastValues.INFO);
            this.fnLoad();
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when requesting dataspace membership.", Constants.ToastValues.DANGER);
            this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Error when requesting dataspace owner validation.", "Unexpected Error.");

            console.error(error);
          });
      },
      fnValidateDID() {

        var url = `${this.$apiBase}/organizations/validate/did`;
        // Flow: Validate Did
        var data = {
          dataspaceId: this.form.dataspaceId,
          organizationId: this.form.id,
          didOrganization: this.validationData["did"],
          updatedBy: this.currentUser["username"]
        };
        // console.log("Call URL", url);
        this.$axios.doPost(url, data)
          .then(response => {
            console.log(response);

            this.progressModel.statusList[1]["status"] = Constants.StepProgressStatus.FINISHED;
            this.progressModel.statusList[1]["tooltip"] = "Validation Successful";
            // Update Organization data.
            this.fnLinkToDataspace();

          })
          .catch(error => {
            var errorText = findProperty(error, "detail") ?? "Error when validating DID method.";

            this.fnShowToast("Unexpected error.", errorText, Constants.ToastValues.DANGER);
            this.fnUpdateProgressStatus(1, Constants.StepProgressStatus.ERROR, "Error when validating DID method.", "Unexpected Error.");
            console.error(error);
          });
      },
      fnSubmitForm(event, update) {
        this.v$.$validate()
          .then((result) => {
            console.log("Validate result: ", result);
            // Form is valid, proceed with submission

            if (result) {
              let entity = this.fnGetEntity();

              entity["dataspaceId"] = undefined;
              update = update == undefined ? stringHasValue(this.form.id) : update;

              var url = update ? `${this.$apiBase}/organizations/update` : `${this.$apiBase}/organizations/insert`;

              console.log(update, url);
              this.$axios.doPost(url, entity)
                .then(response => {
                  console.log(response);

                  if (!update) {
                    this.form.id = response.insertedId;
                    this.form.did = response.did;
                  }
                  //Insert Request Membership
                  let requestUrl = `${this.$apiBase}/membership-request/request`;
                  let requestEntity = {
                    organizationId: this.form.id,
                    requestedBy: this.currentUser["username"],
                    dataspaceId: this.form.dataspaceId,
                  };
                  this.$axios.doPost(requestUrl, requestEntity)
                    .then(response => {
                      console.log("Request to the Dataspace response:", response);
                      this.fnShowToast("Request Successful.", "The Request to the Dataspace has been sent.", Constants.ToastValues.INFO);
                      this.fnLoad();
                    })
                    .catch(error => {
                      this.fnShowToast("Unexpected error.", "Error when requesting dataspace membership.", Constants.ToastValues.DANGER);
                      console.log(error);
                      this.fnLoad();
                    });
                })
                .catch(error => {
                  this.fnShowToast("Unexpected error.", "Error when requesting dataspace membership.", Constants.ToastValues.DANGER);
                  console.log(error);
                });
            }
            else {
              console.log(this.v$.$errors);
            }
          })
          .catch(error => {
            console.log(error);
          });
      },
      fnGetEntity() {
        let properties = {};

        if (arrayHasValue(this.entityProperties)) {
          this.entityProperties.forEach((property) => {
            properties[property.name] = property.value;
          });
        }
        return {
          ...this.form,
          properties: properties,
          updatedBy: this.currentUser["username"]
        }
      },
      async fnValidateDid() {
        try {
          this.$axios.doGet(`${this.$apiBase}/organizations/validate-did/${this.form.id}`)
            .then(response => {
              //console.log(response);
              this.form.validated = response.valid;
              if (response.valid) {
                this.fnShowToast("Validation Successful.", "The Organization DID was validated successfully.", Constants.ToastValues.INFO);
              }
              else {
                //alert(response.message);
                this.fnShowToast("Validation Failed.", "The Organization DID was not valid.", Constants.ToastValues.WARNING);
                console.log(response.message);
              }
            })
            .catch(error => {
              console.error(error.response);
              this.fnShowToast("Unexpected error.", "Error when validating Organization DID.", Constants.ToastValues.DANGER);
            });
        } catch (error) {
          console.error(error);
          this.fnShowToast("Unexpected error.", "Error when validating Organization DID.", Constants.ToastValues.DANGER);
        }
      },
      async fnLoadCustomProperties() {
        this.entityProperties = [];
        // Load custom properties for entity.
        this.$axios.doGet(this.$apiBase + '/configuration/entity/companies')
          .then(response => {
            console.log(response);

            if (response && arrayHasValue(response.additionalProperties)) {

              this.entityProperties = response.additionalProperties;

              this.form.properties = this.form.properties || {};

              this.entityProperties.forEach((property, index) => {
                this.entityProperties[index]["value"] = this.form.properties[property.name] ?? "";
              });
            }
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when getting 'company' configuration.", Constants.ToastValues.DANGER);
            console.error(error.response);
          });
      },
      fnToggleRequestsHistory() {
        this.expandDetails = !this.expandDetails;
      },
      fnFormatDate(timestamp) {
        return formatDateToLocale(timestamp);
      },
      fnBack() {
        this.$router.push({ name: "dataspaces" });
      },
      fnHasValue(val) {
        return stringHasValue(val);
      },
    }
  }
</script>

<style scoped>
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

    .modal-content {
      background: white;
      border-radius: 8px;
      width: 100%;
      max-width: 600px;
      max-height: 80vh;
      overflow-y: auto;
      box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
    }

    .modal-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 1rem 1.5rem;
      border-bottom: 1px solid #e5e7eb;
    }

      .modal-header h3 {
        margin: 0;
        font-size: 1.25rem;
        font-weight: 600;
      }

    .close-btn {
      background: none;
      border: none;
      font-size: 1.5rem;
      cursor: pointer;
      color: #6b7280;
    }

    .modal-body {
      padding: 1.5rem;
    }

    .modal-footer {
      display: flex;
      justify-content: flex-end;
      padding: 1rem 1.5rem;
      border-top: 1px solid #e5e7eb;
      gap: 0.75rem;
    }

    /* Button Styles */
    .select-method-btn {
      display: flex;
      justify-content: space-between;
      align-items: center;
      width: 100%;
      padding: 0.75rem 1rem;
      background-color: white;
      border: 1px solid #d1d5db;
      border-radius: 0.375rem;
      color: #374151;
      font-size: 1rem;
      cursor: pointer;
      transition: all 0.2s;
    }

      .select-method-btn:hover {
        border-color: #9ca3af;
        background-color: #f9fafb;
      }

    .edit-icon {
      margin-left: 0.5rem;
      opacity: 0.7;
    }

    .btn {
      padding: 0.5rem 1rem;
      border-radius: 0.375rem;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.2s;
    }

    .btn-primary {
      background-color: var(--primary-color, #4f46e5);
      color: white;
      border: 1px solid transparent;
    }

      .btn-primary:hover {
        background-color: #4338ca;
      }

    .btn-secondary {
      background-color: #f3f4f6;
      color: #374151;
      border: 1px solid #d1d5db;
    }

      .btn-secondary:hover {
        background-color: #e5e7eb;
      }

    /* Form Styles */
    .form-input,
    .form-input:focus {
      width: 100%;
      padding: 0.5rem 0.75rem;
      border: 1px solid #d1d5db;
      border-radius: 0.375rem;
      font-size: 1rem;
      line-height: 1.5;
    }

      .form-input:focus {
        outline: none;
        border-color: #4f46e5;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.1);
      }

    .form-group {
      margin-bottom: 1rem;
    }

    .form-label {
      display: block;
      margin-bottom: 0.5rem;
      font-size: 0.875rem;
      font-weight: 500;
      color: #374151;
    }

      .form-label.bold {
        font-weight: 600;
      }

    .text-red-600 {
      color: #dc2626;
    }

    .text-sm {
      font-size: 0.875rem;
    }

    .block {
      display: block;
    }

    .mt-1 {
      margin-top: 0.25rem;
    }

    .toggle-icon {
      float: right;
      font-size: 1.5rem;
      color: var(--primary-color);
    }

    .section-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 0.8rem 1.2rem;
      cursor: pointer;
      background: #f0f0f0;
    }

    .section-header:hover {
      filter: brightness(97%);
      border-radius: 12px;
    }

    .section-state {
      padding: 0.3rem 0.8rem;
      font-size: 0.8rem;
    }

    .form-container {
      max-width: 800px;
      /*margin: 2rem auto;*/
      margin: 0 auto;
      padding: 2rem;
      background: white;
      border-radius: 12px;
      box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }

    .form-group {
      margin-bottom: 1rem;
    }

    .submit-btn {
      width: 40%;
      padding: 1rem;
      margin: 1rem;
      background: var(--secondary-color);
      color: white;
      border: none;
      border-radius: 6px;
      font-size: 1.1rem;
      font-weight: 600;
      cursor: pointer;
      transition: transform 0.2s ease, background 0.3s ease;
    }

      .submit-btn:hover {
        background: #3aa876;
        transform: translateY(-1px);
      }

    .section-section {
      background: #f0f0f0;
      padding: 1.5rem;
      border-radius: 8px;
      margin-bottom: 2rem;
    }
    .section-title {
      margin-bottom: 0;
      margin-top: 0;
    }

    @media (max-width: 768px) {
      .section-container {
        padding: 1rem;
      }

      .section-details {
        grid-template-columns: 1fr;
      }

      .form-grid {
        grid-template-columns: 1fr;
      }

      .form-container {
        margin: 1rem;
        padding: 1.5rem;
      }
      .dataspace-list {
        grid-template-columns: 1fr;
      }
    }
</style>
