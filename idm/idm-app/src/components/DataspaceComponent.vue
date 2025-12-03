 <template>
  <div v-if="visible" class="modal-overlay">
    <div class="modal-content max-width-800">
      <div class="modal-header">
        <h3>{{ entity.name }}</h3>
        <button @click="fnClose" class="close-btn">&times;</button>
      </div>
      <div class="modal-body">
        <form id="frmRegister" name="frm-register" ref="frmRegister" class="registration-form">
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
              <!--<label v-if="v$.entity.name.$error" class="text-red-600 text-sm">Issuer DID is required.</label>-->
              <label class="form-label">Issuer DID</label>
              <!--<span v-if="v$.entity.batch.$error">ISsuer DID is required.</span>-->
              <input v-model="entity.did" type="text" class="form-input">
            </div>
            <div class="form-group">
              <label v-if="v$.entity.responsible.name.$error" class="form-label text-red-600 text-sm">Responsible Name is required.</label>
              <label v-else class="form-label">Responsible Name</label>
              <input v-model="entity.responsible.name" type="text" class="form-input" required>
            </div>
            
            <div class="form-group">
              <template v-if="v$.entity.responsible.email.$error">
                <label v-if="v$.entity.responsible.email.required.$invalid" class="form-label text-red-600 text-sm">Responsible Email is required.</label>
                <label v-if="v$.entity.responsible.email.email.$invalid" class="form-label text-red-600 text-sm">Responsible Email has Invalid format.</label>
              </template>
              <label v-else class="form-label">Responsible Email</label>
              <input v-model="entity.responsible.email" type="email" class="form-input" required>
            </div>
            
            <validation-method-component v-model="entity.validationMethod" />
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
                  <tag-component v-if="property.htmlControl=='tag-control'" inputClass="form-input" name="tag-component"
                                 :modelValue="property.value" @updateModelValue="fnUpdateTags($event, index)"
                                 :allowCustom="true" :suggestion="property.suggestionData" :apiBase="$apiBase"
                                 @evFocusNext="fnFocusButton" @evError="fnError" ></tag-component>
                  <!--<tag-input-component v-if="property.htmlControl=='tag-control'" inputClass="form-input" name="tag-component"
                      v-model="property.value" :allowCustom="true" :suggestion="property.suggestionData
                       " @onFocusNext="fnFocusButton" />-->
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
            <div class="form-group text-area-group">
              <button v-if="entity.policyId" @click.prevent="fnOpenPolicyAgreement" class="action-btn half" ref="btnEditPolicy">
                Edit Policy Agreement
              </button>
              <button v-else @click.prevent="fnOpenPolicyAgreement" class="action-btn half" ref="btnUploadPolicy">
                Create Policy Agreement
              </button>
            </div>
          </div>
          <button v-if="entity.id" type="button" class="submit-btn" @click="fnSubmitForm">Update Dataspace</button>
          <button v-else type="button" class="submit-btn" @click="fnSubmitForm">Register Dataspace</button>
        </form>
      </div>
    </div>
  </div>
  
  <i-frame-component :title="iframe.title" :isOpen="iframe.isOpen" :url="iframe.url" @onClose="fnClosePolicyAgreement" />
</template>

<script>
  import { useVuelidate } from '@vuelidate/core';
  import { required, email } from '@vuelidate/validators';

  import { arrayHasValue, stringHasValue, numberIsValid } from '@/utils/Utils';

  import Constants from "@/utils/Constants.js";

  import BubbleComponent from "@/components/BubbleComponent.vue";
  //import TagInputComponent from "@/components/TagInputComponent.vue";
  import SelectComponent from "@/components/SelectComponent.vue";
  import iFrameComponent from "@/components/iFrameComponent.vue";
  import ValidationMethodComponent from "@/components/ValidationMethodComponent.vue";
  
  const mustBeTrue = (value) => { return value == true };

  export default {
    name: "DataspaceComponent",
    emits: ["onError", "onClose", "onSave", "onUpdate"],
    setup() {
      return { v$: useVuelidate({ $scope: "dataspace" }) }
    },
    components: {
      BubbleComponent,
      //TagInputComponent,
      SelectComponent,
      iFrameComponent,
      ValidationMethodComponent
    },
    props: {
      dataspace: Object,
      isOpen: Boolean,
      currentUser: Object,
      organization: Object
    },
    data() {
      return {
        loading: true,
        editing: false,
        entity: {
          id: undefined,
          name: undefined,
          did: undefined,
          responsible: {
            name: undefined,
            email: undefined
          },
          properties: undefined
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
          url: ""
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
      }
    },
    validations() {
      return {
        entity: {
          name: { required },
          //did: { required, pattern: didWebPattern },
          responsible: { name: { required }, email: { required, email } }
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
      isOpen: function (val) {
        console.log("watch - isOpen - val: ", val);
        if (val == true) {
          this.fnLoadCustomProperties();
          this.entity = this.dataspace;
          if (stringHasValue(this.entity.id)) {
            this.name.isValid = true;
          }
          else {
            this.fnValidateName(this.entity.name);
          }
        }
        this.visible = val;
      },
      dataspace: function (val) {
        this.entity = val;
      }
    },
    methods: {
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
              console.log("Entity: ", entity);

              this.$axios.doPost(url, entity)
                .then(response => {
                  console.log(response);

                  //this.success = true;
                  if (stringHasValue(this.entity.id)) {
                    this.$emit("onUpdate");
                  }
                  else {
                    this.$emit("onSave", response["upsertedId"]);
                  }
                  this.entity.id = response["upsertedId"];
                  this.fnClose();
                })
                .catch(error => {
                  this.$emit("onError", "Unexpected error.", "Error when registering dataspaces.", error);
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
        
        return {
          ...this.entity,
          organization: this.organization,
          properties: properties
        };
      },
      fnLoadCustomProperties() {
        this.entityProperties = [];
        // Load custom properties for entity.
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
          })
          .catch(error => {
            //this.fnShowToast("Unexpected error.", "Error when getting 'dataspace' configuration.", Constants.ToastValues.DANGER);
            this.$emit("onError", "Unexpected error.", "Error when getting 'dataspace' configuration.", error);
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
              
              if (response && numberIsValid(response["docId"]) && response["docId"] > 0)
              {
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
                        this.clmAnalysis.text = firstValue
                        this.bubble.text = firstValue;
                        this.bubble.show = true;
                      }
                    }
                    this.clmAnalysis.loading = false;
                  })
                  .catch(error => {
                    this.$emit("onError", "Unexpected error.", "Error when getting description analysis from CLM tool.", error);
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
              this.$emit("onError", "Unexpected error.", "Error when calling CLM analysis tool.", error);
              console.log(error);
              this.clmAnalysis.loading = false;
            });
        }
      },
      fnIgnoreAll() {
        this.bubble.show = false;
        this.bubble.ignoreSuggestion = true;
      },
      fnClose() {
        this.bubble.ignoreSuggestion = false;
        this.fnCleanForm();
        //this.visible = false;
        this.$emit('onClose');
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
        if (stringHasValue(this.entity.policyId)) {
          this.$refs.btnEditPolicy.focus();
        } else {
          this.$refs.btnUploadPolicy.focus();
        }
      },
      fnOpenPolicyAgreement() {
        this.iframe = {
          title: "Policy Agreement",
          isOpen: true,
          url: process.env.BASE_URL+"LegalAgreement.htm"
        }
      },
      fnClosePolicyAgreement() {
        this.iframe.isOpen = false;
      },
      fnHasValue(text)
      {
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
              this.$emit("onError", "Unexpected error.", "Error when Validating Name.", error);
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
          console.log("entityProperties Updated: ", this.entityProperties[index]);
        }
      },
      fnError(message) {
        this.$emit("onError", message.title, message.message, Constants.ToastValues.DANGER);
      }
    }
  };
</script>
<style scoped>
  .description {
    color: #666;
    line-height: 1.6;
    margin-bottom: 1.5rem;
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
    max-height: 80%;
    overflow-y: auto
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

  .form-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.5rem;
    margin-bottom: 2rem;
  }

  .form-group {
    margin-bottom: 0.5rem;
    position: relative;
  }

  .text-area-group {
    grid-column: span 2;
  }

  .submit-btn {
    width: 100%;
    padding: 1rem;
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

  .max-width-800 {
    max-width: 800px;
  }

  .link {
    cursor: pointer;
  }

  .link:hover {
    border-bottom: solid 1px;
  }
  .action-btn {
    background-color: var(--inactive-gray);
  }
    .action-btn:hover {
      background-color: var(--inactive-gray);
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

</style>
