<template>
  <div class="section-container">
    <div class="section-section">
      <div class="form-container" style="max-width: 1084px">
        <h2 class="form-title">Dataspace</h2>
        <loading-component v-if="loading.main" size="big" :show="loading.main"></loading-component>
        <form v-else id="frmRegister" name="frm-register" ref="frmRegister" class="registration-form">
          <div class="form-grid">
            <div class="form-group">
              <label v-if="v$.entity.name.$error" class="form-label text-red-600 text-sm">Dataspace Name is required.</label>
              <label v-if="v$.name.isValid.$error" class="form-label text-red-600 text-sm">Dataspace Name is not valid.</label>
              <label v-else class="form-label">Dataspace Name</label>
              <input v-if="fnHasValue(entity.id)" v-model="entity.name" type="text" class="form-input" readonly disabled>
              <template v-else>
                <input v-model="entity.name" type="text" class="form-input" required
                       @blur="fnValidateName(entity.name)" :class=" {'form-input-error': name.notValid }">
                <div v-if="name.isValid" class="icon check">&#10003;</div>
                <div v-if="name.notValid" class="icon cross" :title="name.message">❌</div>
                <span v-if="name.loading" class="icon loading"></span>
              </template>
            </div>
            <div class="form-group">
            </div>
            <!--<div class="form-group">-->
            <!--<label v-if="v$.entity.name.$error" class="text-red-600 text-sm">Issuer DID is required.</label>-->
            <!--<label class="form-label">Issuer DID</label>-->
            <!--<span v-if="v$.entity.batch.$error">ISsuer DID is required.</span>-->
            <!--<input v-model="entity.did" type="text" class="form-input">
            </div>-->
            <!--Responsible Name --->
            <div class="form-group">
              <label v-if="v$.entity.responsible.name.$error" class="form-label text-red-600 text-sm">Responsible Name is required.</label>
              <label v-else class="form-label">Responsible Name</label>
              <input v-model="entity.responsible.name" type="text" class="form-input" required>
            </div>
            <!--Responsible Email --->
            <div class="form-group">
              <template v-if="v$.entity.responsible.email.$error">
                <label v-if="v$.entity.responsible.email.required.$invalid" class="form-label text-red-600 text-sm">Responsible Email is required.</label>
                <label v-if="v$.entity.responsible.email.email.$invalid" class="form-label text-red-600 text-sm">Responsible Email has Invalid format.</label>
              </template>
              <label v-else class="form-label">Responsible Email</label>
              <input v-model="entity.responsible.email" type="email" class="form-input" required>
            </div>
            <!-- Dataspace Validation method --->
            <validation-method-component v-model="entity.validationMethod" :validation="v$.entity.validationMethod" :authorityEmail="entity.responsible.email" />

            <loading-component v-if="loading.properties" size="medium" :show="loading.properties"></loading-component>
            <template v-else>
              <!--Here we will put additiona values--->
              <template v-for="(property, index) in entityProperties" :key="index">
                <template v-if="['tag-control', 'textarea'].includes(property.htmlControl)">
                  <div class="form-group text-area-group">
                    <label class="form-label">
                      {{ property.text }}
                      <span v-if="property.htmlControl=='textarea'">
                        <!--<img src="@/assets/idea-icon-1.png" alt="AI idea" width="24" height="24" />-->
                        <!--<img src="@/assets/idea-icon-2.png" alt="AI idea" width="22" height="27" />-->
                        <img v-if="!clmAnalysis.loading" src="@/assets/idea-icon-3.png" alt="AI idea" width="25" height="30" class="link" @click="fnValidateDescription(property.value)" />
                        <span v-if="clmAnalysis.loading" class="loader"></span>
                      </span>
                    </label>
                    <textarea v-if="property.htmlControl=='textarea'" v-model="property.value" class="form-input" rows="4"
                              @blur="fnBlurDescription(property.value)"></textarea>
                    <bubble-component v-if="property.htmlControl=='textarea'"
                                      :visible="bubble.show" :text="bubble.text"
                                      @onAccept="property.value=bubble.text" @onCloseBubble="bubble.show=false"
                                      @onIgnore="bubble.show = false" @onIgnoreAll="fnIgnoreAll" />
                    <!--<tag-input-component v-if="property.htmlControl=='tag-control'" inputClass="form-input"
     name="tag-component" v-model="property.value" :allowCustom="true"
     :suggestion="property.suggestionData" @onFocusNext="fnFocusButton" />-->
                    <tag-component v-if="property.htmlControl=='tag-control'" inputClass="form-input" name="tag-component" 
                                   :modelValue="property.value" :allowCustom="true" :suggestion="property.suggestionData" :apiBase="$apiBase"
                                   @evFocusNext="fnFocusButton" @evError="fnError" @updateModelValue="fnUpdateTags($event, index)"></tag-component>
                  </div>
                </template>
                <template v-else>
                  <div class="form-group">
                    <label class="form-label">
                      {{ property.text }}
                    </label>
                    <input v-if="property.htmlControl=='input-email'" v-model="property.value" type="email" class="form-input" />
                    <input v-if="property.htmlControl=='input-text'" v-model="property.value" type="text" class="form-input" />
                    <select-component v-if="property.htmlControl=='select'" v-model="property.value" selectClass="form-select"
                                      :catalogUrl="property.url" :arrayProperty="property.arrayProperty" :itemsArray="property.items"
                                      :optionValue="property.itemValue" :optionText="property.itemText" />
                  </div>
                </template>
              </template>
            </template>
            <!-- Here we will set the sharing level --->
            <div class="form-group">
              <label class="form-label">Privacy level:</label>
              <select v-model="entity.accessLevel" class="form-select" ref="cboAccessLevel">
                <option value="0">NO Access</option>
                <option value="1">Discoverable</option>
                <option value="2">Basic Information</option>
                <option value="3">Dataspace Properties</option>
              </select>
            </div>
            <div class="form-group">
              <label class="form-label">&nbsp;</label>
              <div v-if="entity.accessLevel == 0">
                <label class="form-label margin-top-1rem">No Access.</label>
                <p>Nothing will be shared and the Dataspace won't be shown at the "Available dataspaces".</p>
              </div>
              <div v-if="entity.accessLevel == 1">
                <label class="form-label margin-top-1rem">Discoverable.</label>
                <p>The dataspace will be shown at the "Available dataspaces". </p>
                <p>These properties will be shared:</p>
                <div style="margin-left:2rem;">
                  <input type="checkbox" value="" disabled checked /> Dataspace Name.
                </div>
              </div>
              <div v-if="entity.accessLevel == 2">
                <label class="form-label margin-top-1rem">Basic Information.</label>
                <p>The dataspace will be shown at the "Available dataspaces".</p>
                <p>The properties that will be shared:</p>
                <div style="margin-left:2rem;">
                  <input type="checkbox" value="" disabled checked /> Dataspace Name.<br />
                  <input type="checkbox" value="" disabled checked /> Responsible Name.<br />
                  <input type="checkbox" value="" disabled checked /> Responsible email.<br />
                </div>
              </div>
              <div v-if="entity.accessLevel == 3">
                <label class="form-label margin-top-1rem">Dataspace Properties.</label>
                <p>The dataspace will be shown at the "Available dataspaces".</p>
                <p>The properties that will be shared:</p>
                <div style="margin-left:2rem;">
                  <input type="checkbox" value="" disabled checked /> Dataspace Name.<br />
                  <input type="checkbox" value="" disabled checked /> Responsible Name.<br />
                  <input type="checkbox" value="" disabled checked /> Responsible email.<br />
                  <input type="checkbox" value="" disabled checked /> Issuer DID.<br />
                  <template v-for="(property, index) in entityProperties" :key="index">
                    <input type="checkbox" :value="property.name" disabled checked /> {{ property.text }}.
                    <br />
                  </template>
                  <input type="checkbox" value="" disabled checked /> Member List.<br />
                  <input type="checkbox" value="" disabled checked /> Documents.<br />
                </div>
              </div>
            </div>
            <div class="form-group text-area-group">
              <button v-if="entity.policyId" @click.prevent="fnOpenPolicyAgreement" class="action-btn half color-inactive-gray" ref="btnEditPolicy">
                Policy Agreement
              </button>
              <button v-else @click.prevent="fnOpenPolicyAgreement" class="action-btn half color-inactive-gray" ref="btnUploadPolicy">
                Policy Agreement
              </button>
            </div>
            <div class="form-group text-area-group">
              <div class="collaboration-section">
                <div class="section-header">
                  <h2 class="section-title">Dataspace Documents</h2>
                  <button @click.prevent="fnOpenUploadFiles" class="action-btn color-inactive-gray fit-content padding-05rem">
                    Upload Documents
                  </button>
                </div>
                <loading-component v-if="loading.documents" size="medium" :show="loading.documents" />
                <template v-else>
                  <!-- Here we will show the files uploaded for this dataspace.-->
                  <file-table-component v-if="fnArrayHasValue(documentList)" v-model="documentList"
                                        :dataspaceId="entity.id" :showTitle="false"
                                        @onDownload="fnShowToast" @onDelete="fnShowToast" 
                                        @onError="fnShowToast" @onSaveMetadata="fnShowToast"/>
                  <div v-else class="empty-state">
                    <p>No documents found.</p>
                  </div>
                </template>
              </div>
            </div>
          </div>
          <button v-if="entity.id" type="button" class="submit-btn fit-content" @click="fnSubmitForm">Update Dataspace</button>
          <button v-else type="button" class="submit-btn fit-content" @click="fnSubmitForm">Register Dataspace</button>
          <button type="button" class="secondary-btn" @click="fnBack">Back</button>
        </form>
      </div>
    </div>
  </div>
  <toast-component :show="toast.show" :title="toast.title"
                   :message="toast.message" :severity="toast.severity"
                   @onClose="fnCloseToast">
  </toast-component>
  <i-frame-component :title="iframe.title" :isOpen="iframe.isOpen" :url="iframe.url" v-model="iframe.policy" @onClose="fnClosePolicyAgreement" />
  <create-policy-component :title="policyObject.title" :isOpen="policyObject.isOpen" v-model="policyObject.policy" @onClose="fnClosePolicyAgreement" />
  <file-uploader-component :isOpen="showUploadFiles" :dataspaceId="entity.id"
                           @onClose="fnCloseUploadFiles"
                           @onUploaded="fnUploadedDocuments"
                           @onError="fnShowToast" />
</template>
<script>

  import ToastComponent from "@/components/ToastComponent.vue";
  import BubbleComponent from "@/components/BubbleComponent.vue";
  import SelectComponent from "@/components/SelectComponent.vue";
  import iFrameComponent from "@/components/iFrameComponent.vue";
  import CreatePolicyComponent from "@/components/CreatePolicyComponent.vue";
  import ValidationMethodComponent from "@/components/ValidationMethodComponent.vue";
  import FileUploaderComponent from '@/components/FileUploaderComponent.vue';
  import LoadingComponent from '@/components/LoadingComponent.vue';
  import FileTableComponent from '@/components/FileTableComponent.vue';

  import { useVuelidate } from '@vuelidate/core';
  import { required, email, requiredIf } from '@vuelidate/validators';

  import { arrayHasValue, stringHasValue, tryParseInt, numberIsValid, } from '@/utils/Utils';

  import { userService } from "@/services/UserService.js";

  import Constants from "@/utils/Constants.js";

  const mustBeTrue = (value) => { return value == true };

  // Regular expression for a valid DID Web (e.g., did:web:example.com)
  //const didWebPattern = helpers.regex('didWebPattern', /^did:web:[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*$/);
  //const didWebPattern = helpers.regex('didWebPattern', /^did:web:.+/);

  export default {
    emits: ["updateEvent"],
    setup() {
      return { v$: useVuelidate({ $scope: "dataspace" }) }
    },
    components: {
      BubbleComponent,
      SelectComponent,
      iFrameComponent,
      ToastComponent,
      CreatePolicyComponent,
      ValidationMethodComponent,
      FileUploaderComponent,
      LoadingComponent,
      FileTableComponent
    },
    props: {
      kUser: Object,
    },
    data() {
      return {
        editing: false,
        entity: {
          id: undefined,
          name: undefined,
          did: undefined,
          responsible: {
            name: undefined,
            email: undefined
          },
          properties: undefined,
          accessLevel: 2
        },
        entityProperties: [],
        visible: false,
        bubble: {
          show: false,
          text: "",
          ignoreSuggestion: false
        },
        iframe: {
          title: "",
          isOpen: false,
          url: "",
          policy: {}
        },
        policyObject: {
          title: "",
          isOpen: false,
          policy: {}
        },
        clmAnalysis: {
          loading: false,
          docId: 0,
          text: ""
        },
        name: {
          isValid: false,
          notValid: false,
          loading: false,
          message: ""
        },
        currentUser: {},
        dataspace: undefined,
        organization: undefined,
        toast: {
          show: false,
          title: "",
          message: "",
          severity: ""
        },
        showUploadFiles: false,
        documentList: [],
        loading: {
          documents: false,
          main: false,
          properties: false
        },
        validationMethods: Constants.DataspaceValidationMethods
      }
    },
    validations() {
      return {
        entity: {
          name: { required },
          //did: { required, pattern: didWebPattern },
          responsible: { name: { required }, email: { required, email } },
          validationMethod: {
            validationMethod: { required },
            validationData: {
              did: { requiredIf: requiredIf(() => { return this.entity.validationMethod.validationMethod == this.validationMethods.DID.value; }) },
              dapsIssuer: { requiredIf: requiredIf(() => { return this.entity.validationMethod.validationMethod == this.validationMethods.DAPS.value; }) },
              keycloakUrl: { requiredIf: requiredIf(() => { return this.entity.validationMethod.validationMethod == this.validationMethods.KEYCLOAK.value; }) },
              keycloakRealm: { requiredIf: requiredIf(() => { return this.entity.validationMethod.validationMethod == this.validationMethods.KEYCLOAK.value; }) },
              keycloakClientId: { requiredIf: requiredIf(() => { return this.entity.validationMethod.validationMethod == this.validationMethods.KEYCLOAK.value; }) },
              azureClienId: { requiredIf: requiredIf(() => { return this.entity.validationMethod.validationMethod == this.validationMethods.AZURE_AD_B2C.value; }) },
              azureFlowName: { requiredIf: requiredIf(() => { return this.entity.validationMethod.validationMethod == this.validationMethods.AZURE_AD_B2C.value; }) },
              azureApiId: { requiredIf: requiredIf(() => { return this.entity.validationMethod.validationMethod == this.validationMethods.AZURE_AD_B2C.value; }) },
            }
          }
        },
        name: {
          isValid: { mustBeTrue }
        }
      };
    },
    created() {
      console.log("Asset Details Component: Created");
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
        this.loading.main = true;
        // Load dataspace from API
        userService.getUser(this.$apiBase).then(user => {

          this.currentUser = user;
          this.$emit("updateEvent", Constants.ApplicationEvents.USER, this.currentUser);

          if (user) {

            this.entity.responsible.name = `${this.currentUser["firstName"]} ${this.currentUser["lastName"]}`;
            this.entity.responsible.email = this.currentUser["email"];

            if (stringHasValue(user["dataspaceId"])) {
              // Load dataspace from API
              this.fnLoadDataspace(user["dataspaceId"]);
            }
            else {
              this.fnLoadCustomProperties();
              this.loading.main = false;
            }
            if (stringHasValue(user["organizationId"])) {
              this.fnLoadOrganization(user["organizationId"]);
            }
            else {
              this.organization = {
                id: undefined,
                dataspaceId: undefined,
                responsible: {
                  name: `${this.currentUser["firstName"]} ${this.currentUser["lastName"]}`,
                  email: this.currentUser["email"],
                },
                updatedBy: this.currentUser["username"],
              };

              console.log("fnLoad - kUser: ", this.kUser);
              if (arrayHasValue(this.kUser["tokenParsed"]["organization"])) {
                this.organization.name = this.kUser["tokenParsed"]["organization"][0];
                this.entity.name = this.kUser["tokenParsed"]["organization"][0];
                this.fnValidateName(this.entity.name);
              }
            }
          }
        }).catch(error => {
          this.fnShowToast("Unexpected error.", "Error when loading 'User' data.", Constants.ToastValues.DANGER);
          console.error(error);
          this.loading.main = false;
        });
      },
      fnLoadOrganization(orgId) {
        this.$axios.doGet(`${this.$apiBase}/organizations/get/${orgId}`)
          .then(response => {
            console.log("fnLoadOrganization - organization: ", response);
            this.organization = response;
            if (!stringHasValue(this.currentUser["dataspaceId"])) {
              this.entity.name = this.organization["name"];
              this.fnValidateName(this.entity.name);
            }
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when loading the Organization information.", Constants.ToastValues.DANGER);
            console.error(error.response);
          });
      },
      fnLoadDataspace(dataspaceId) {
        this.loading.main = true;
        this.$axios.doGet(`${this.$apiBase}/dataspaces/get/${dataspaceId}`)
          .then(response => {
            this.entity = response;
            console.log("Dataspace: ", this.entity);
            if (stringHasValue(this.entity.id)) {
              this.name.isValid = true;
            }
            this.fnLoadCustomProperties();
            this.fnLoadDocuments();
            this.loading.main = false;
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when loading the Dataspace information.", Constants.ToastValues.DANGER);
            console.error(error.response);
            this.loading.main = false;
          });
      },
      fnLoadDocuments() {
        if (stringHasValue(this.entity.id)) {
          this.loading.documents = true;
          this.$axios.doGet(`${this.$apiBase}/upload-files/list/${this.entity.id}`)
            .then(response => {
              //console.log("fnLoadDocuments - response: ", response);
              this.documentList = response || [];
              this.loading.documents = false;
            })
            .catch(error => {
              this.fnShowToast("Unexpected error.", "Error when loading the Dataspace documents.", Constants.ToastValues.DANGER);
              console.error(error.response);
              this.loading.documents = false;
            });
        }
      },
      fnSubmitForm() {
        this.v$.$validate()
          .then((result) => {
            console.log("Validate result: ", result);
            // Form is valid, proceed with submission
            //this.ds2Id = this.generateToken();
            if (result) {
              let entity = this.fnGetEntity();
              var url = `${this.$apiBase}/dataspaces/save`;
              if (stringHasValue(this.entity.id)) {
                url = `${this.$apiBase}/dataspaces/update`;
              }
              console.log("URL: ", url);
              //console.log("Entity: ", entity);

              this.$axios.doPost(url, entity)
                .then(response => {
                  console.log(response);

                  //this.success = true;
                  if (stringHasValue(this.entity.id)) {
                    //this.$emit("onUpdate");
                    this.fnShowToast("Dataspace Updated.", "The dataspace has been updated.", Constants.ToastValues.INFO);
                  }
                  else {
                    //this.$emit("onSave", response["upsertedId"]);
                    this.fnShowToast("Dataspace Registered.", "The dataspace has been registered.", Constants.ToastValues.INFO);
                    this.entity.id = response["upsertedId"];
                  }
                  //this.fnClose();
                })
                .catch(error => {
                  //this.$emit("onError", "Unexpected error.", "Error when registering dataspaces.", error);
                  this.fnShowToast("Unexpected error.", "Error when registering dataspaces.", Constants.ToastValues.DANGER);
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
        this.entity["updatedBy"] = this.currentUser["username"];
        this.entity["accessLevel"] = tryParseInt(this.entity["accessLevel"], 0);

        return {
          ...this.entity,
          organization: this.organization,
          properties: properties
        };

      },
      fnLoadCustomProperties() {
        this.entityProperties = [];
        this.loading.properties = true;
        // Load custom properties for entity.
        console.log("fnLoadCustomProperties:",);
        this.$axios.doGet(this.$apiBase + '/configuration/entity/dataspaces')
          .then(response => {
            //console.log(response);

            if (response && arrayHasValue(response.additionalProperties)) {

              this.entityProperties = response.additionalProperties.sort((a, b) => (a.orderIndex ?? 0) - (b.orderIndex ?? 0));

              this.entity.properties = this.entity.properties || {};
              this.entityProperties.forEach((property, index) => {
                this.entityProperties[index]["value"] = this.entity.properties[property.name] ?? "";
              });
            }
            this.loading.properties = false;
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when getting 'dataspace' configuration.", Constants.ToastValues.DANGER);
            //this.$emit("onError", "Unexpected error.", "Error when getting 'dataspace' configuration.", error);
            this.loading.properties = false;
            console.error(error);
          });
      },
      fnBlurDescription(desc) {

        if (!this.bubble.ignoreSuggestion) {
          if (numberIsValid(this.clmAnalysis["docId"]) && this.clmAnalysis["docId"] > 0 && stringHasValue(this.clmAnalysis["text"])) {
            this.bubble.text = this.clmAnalysis["text"];
            this.bubble.show = true;
          }
          else {
            this.fnValidateDescription(desc);
          }
        }
      },
      fnValidateDescription(desc) {

        if (stringHasValue(desc)) {
          this.clmAnalysis.loading = true;
          //The description is valid.
          //let url = `${this.$apiBase}/dataspaces/analize`;
          let url = `https://demo.intuview.com/be_ds2/allInOneWeb//mainEng.php?v2=true&Action=senddocEngAjx`;

          this.$axios.doPost(url, { text: desc })
            .then(response => {
              //console.log(response);
              //{fname: null, filename: "20250604114022.txt", docId: 42, dcid: 42}

              if (response && numberIsValid(response["docId"]) && response["docId"] > 0) {
                this.clmAnalysis = response;
                var analysisUrl = `https://demo.intuview.com/be_ds2/allInOneWeb//mainEng.php?v2=true&Action=getIntuviewInfoFromDB&docid=${response["docId"]}`
                this.$axios.doGet(analysisUrl)
                  .then(analysis => {
                    //console.log(analysis);
                    this.clmAnalysis.analysis = analysis;

                    if (analysis && analysis["similar_docs"]) {
                      var keys = Object.keys(analysis["similar_docs"]);

                      if (arrayHasValue(keys)) {
                        const firstKey = keys[0];
                        const firstValue = analysis["similar_docs"][firstKey].text;
                        this.clmAnalysis.text = firstValue;
                        this.bubble.text = firstValue;
                        this.bubble.show = true;
                      }
                    }
                    this.clmAnalysis.loading = false;
                  })
                  .catch(error => {
                    this.fnShowToast("Unexpected error.", "Error when getting description analysis from CLM tool.", Constants.ToastValues.DANGER);
                    //this.$emit("onError", "Unexpected error.", "Error when getting description analysis from CLM tool.", error);
                    console.log(error);
                    this.clmAnalysis.loading = false;
                  });
              }
              else {
                console.log("The CLM analysis tool does not have a valid response.");
                this.clmAnalysis.loading = false;
              }
            })
            .catch(error => {
              this.fnShowToast("Unexpected error.", "Error when calling CLM analysis tool.", Constants.ToastValues.DANGER);
              //this.$emit("onError", "Unexpected error.", "Error when calling CLM analysis tool.", error);
              console.log(error);
              this.clmAnalysis.loading = false;
            });
        }
      },
      fnIgnoreAll() {
        this.bubble.show = false;
        this.bubble.ignoreSuggestion = true;
      },
      fnBack() {
        this.bubble.ignoreSuggestion = false;
        this.fnCleanForm();
        //this.visible = false;
        //this.$emit('onClose');
        this.$router.push({ name: "dataspaces" });
      },
      fnCleanForm: function () {
        this.entity = {
          id: undefined,
          name: undefined,
          did: undefined,
          responsible: {
            name: undefined,
            email: undefined
          },
          properties: undefined
        };
        this.entityProperties = [];

        //this.$refs.frmSave.reset();
        this.v$.$reset();
      },
      fnFocusButton() {
        console.log(this.$refs);
        this.$refs.cboAccessLevel.focus();
        /*
        if (stringHasValue(this.entity.policyId)) {
          this.$refs.btnEditPolicy.focus();
        } else {
          this.$refs.btnUploadPolicy.focus();
        }*/
      },
      fnOpenPolicyAgreement() {
        this.iframe = {
          title: "Policy Agreement",
          isOpen: true,
          url: process.env.BASE_URL + "LegalAgreement.htm",
          policy: odrlPolicy
        };
        //this.policyObject.title = "Policy Agreement";
        //this.policyObject.isOpen = true;
        //this.policyObject.policy = odrlPolicy;
      },
      fnClosePolicyAgreement() {
        this.iframe.isOpen = false;
        this.iframe.policy = {};

        this.policyObject.isOpen = false;
      },
      fnOpenUploadFiles() {
        this.showUploadFiles = true;
      },
      fnCloseUploadFiles() {
        this.showUploadFiles = false;
      },
      fnUploadedDocuments() {
        this.fnLoadDocuments();
        this.showUploadFiles = false;
      },
      fnHasValue(text) {
        return stringHasValue(text);
      },
      fnValidateName(name) {
        if (stringHasValue(name)) {
          this.name.loading = true;
          this.name.isValid = false;
          this.name.notValid = false;

          var url = `${this.$apiBase}/dataspaces/validate-name`;
          this.$axios.doPost(url, this.entity.name)
            .then(response => {
              if (response && response["valid"]) {
                //Show green success icon
                this.name.isValid = true;
                this.name.message = response["message"];
              }
              else {
                //Show an red cross icon.
                //On hover show message.
                this.name.notValid = true;
                this.name.message = response["message"];
              }
              this.name.loading = false;
            })
            .catch(error => {
              //this.$emit("onError", "Unexpected error.", "Error when Validating Name.", error);
              this.fnShowToast("Unexpected error.", "Error when Validating Dataspace Name.", Constants.ToastValues.DANGER);
              console.log(error);
              this.name.loading = false;
            });
        }
      },
      fnUpdateTags(updateModelEvent, index) {
        //console.log("event: ", updateModelEvent);
        //console.log("Index: ", index);

        if (arrayHasValue(this.entityProperties) && numberIsValid(index) && index >= 0 && index < this.entityProperties.length) {
          this.entityProperties[index]["value"] = updateModelEvent.detail;
          //console.log("entityProperties Updated: ", this.entityProperties[index]);
        }
      },
      fnArrayHasValue(array) {
        return arrayHasValue(array);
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
      fnError(message) {
        this.fnShowToast(message.title, message.message, Constants.ToastValues.DANGER);
      }
    }
  }
  const odrlPolicy = {
    "@context": {
      "@vocab": "https://w3id.org/edc/v0.0.1/ns/"
    },
    "@id": "eu-policy",
    "policy": {
      "@context": "http://www.w3.org/ns/odrl.jsonld",
      "@type": "Set",
      "permission": [
        {
          "action": "use",
          "constraint": {
            "@type": "AtomicConstraint",
            "leftOperand": "eu-dataspace2-location",
            "operator": {
              "@id": "odrl:isAnyOf"
            },
            "rightOperand": [
              "france",
              "belgium"
            ]
          }
        }
      ],
      "prohibition": [],
      "obligation": []
    }
  };
</script>

<style scoped>

  .form-group {
    margin-bottom: 0.5rem;
    position: relative;
  }

  .submit-btn {
    /*width: 100%;*/
    padding: 1rem;
    background: var(--secondary-color);
    color: white;
    border: none;
    border-radius: 6px;
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
    transition: transform 0.2s ease, background 0.3s ease;
    margin-right: 1rem;
  }

    .submit-btn:hover {
      background: #3aa876;
      transform: translateY(-1px);
    }

  .max-width-800 {
    max-width: 800px;
  }

  .link {
    cursor: pointer;
    float: right;
  }

    .link:hover {
      border-bottom: solid 1px;
    }

  .action-btn:hover {
    filter: brightness(95%);
  }

  .loader {
    width: 20px;
    height: 20px;
    border: 4px solid #ddd;
    border-top-color: var(--primary-color);
    border-radius: 50%;
    animation: spin 1s linear infinite;
    display: inline-block;
    margin-right: 1rem;
  }

  @keyframes spin {
    from {
      transform: rotate(0deg);
    }

    to {
      transform: rotate(360deg);
    }
  }

  .icon {
    right: 0;
    font-size: 24px; /* Adjust the size */
    font-weight: bold;
    border-radius: 5px;
    display: block;
    margin-right: 0.4rem;
    position: absolute;
  }

  .loading {
    width: 20px;
    height: 20px;
    border: 4px solid #ddd;
    border-top-color: var(--primary-color);
    border-radius: 50%;
    animation: spin 1s linear infinite;
    margin-top: -1.9rem;
  }

  .check {
    color: green;
    /*background-color: green; /* Green background */
    margin-top: -2.4rem;
  }

  .cross {
    color: red;
    /*background-color: red; /* Red background */
    font-size: 18px; /* Adjust the size */
    margin-top: -2rem;
    cursor: default;
  }

  .section-title {
    font-size: 1.5rem;
    margin-bottom: 0;
  }
  .collaboration-section {
    padding: 1rem;
  }
  .section-header {
    padding: 0;
    cursor:default;
  }
  .section-header:hover {
    filter: brightness(100%);
  }
</style>
