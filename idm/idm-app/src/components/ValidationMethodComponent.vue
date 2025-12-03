<template>
  <div class="form-group text-area-group">
    <div class="form-section">
      <div class="form-group">
        <label v-if="validation.validationMethod.$error" class="form-label text-red-600 text-sm">Validation Method is required.</label>
        <label v-else class="form-label">Validation Method</label>
        <select id="validationMethod" v-model="entity.validationMethod" class="form-input" required @change="fnValMethodChange">
          <option value="">-- Select a method --</option>
          <option v-for="item in itemList" :key="item.value" :value="item.value">
            {{ item.text }}
          </option>
        </select>
      </div>
      <!-- Validation Method Specific Fields -->
      <div class="validation-fields">
        <div class="form-group" v-if="entity.validationMethod === validationMethods.DATASPACE_AUTHORITY.value">
          <label class="form-label">Dataspace Authority Email</label>
          <input type="text" v-model="entity.validationData.authorityEmail" class="form-input" />
        </div>

        <div v-if="entity.validationMethod === validationMethods.DAPS.value">
          <div class="form-group">
            <label v-if="validation.validationData.dapsIssuer.$error" class="form-label text-red-600 text-sm">DAPS Issuer URL is required.</label>
            <label v-else class="form-label">DAPS Issuer URL</label>
            <input type="text" v-model="entity.validationData.dapsIssuer" class="form-input" required />
          </div>
        </div>

        <div v-if="entity.validationMethod === validationMethods.DID.value">
          <div class="form-group">
            <label v-if="validation.validationData.did.$error" class="form-label text-red-600 text-sm">Issuer DID is required.</label>
            <label v-else class="form-label">Issuer DID:</label>
            <input type="text" v-model="entity.validationData.did" class="form-input" required />
          </div>
        </div>
        <div v-if="entity.validationMethod === validationMethods.KEYCLOAK.value">
          <div class="form-group">
            <label v-if="validation.validationData.keycloakUrl.$error" class="form-label text-red-600 text-sm">Keycloak Server URL is required.</label>
            <label v-else class="form-label">Keycloak Server URL</label>
            <input type="text" v-model="entity.validationData.keycloakUrl" class="form-input" required />
          </div>
          <div class="form-group">
            <label v-if="validation.validationData.keycloakRealm.$error" class="form-label text-red-600 text-sm">Realm is required.</label>
            <label v-else class="form-label">Realm</label>
            <input type="text" v-model="entity.validationData.keycloakRealm" class="form-input" required />
          </div>
          <div class="form-group">
            <label v-if="validation.validationData.keycloakClientId.$error" class="form-label text-red-600 text-sm">Client ID is required.</label>
            <label v-else class="form-label">Client ID</label>
            <input type="text" v-model="entity.validationData.keycloakClientId" class="form-input" required />
          </div>
        </div>
        <div v-if="entity.validationMethod === validationMethods.AZURE_AD_B2C.value">
          <div class="form-group">
            <label v-if="validation.validationData.azureClienId.$error" class="form-label text-red-600 text-sm">App Client Id is required.</label>
            <label v-else class="form-label">App Client ID</label>
            <input type="text" v-model="entity.validationData.azureClienId" class="form-input" required />
          </div>
          <div class="form-group">
            <label v-if="validation.validationData.azureFlowName.$error" class="form-label text-red-600 text-sm">User Flow Name is required.</label>
            <label v-else class="form-label">User Flow Name</label>
            <input type="text" v-model="entity.validationData.azureFlowName" class="form-input" required />
          </div>

          <div class="form-group">
            <label v-if="validation.validationData.azureApiId.$error" class="form-label text-red-600 text-sm">API Client ID is required.</label>
            <label v-else class="form-label">API Client ID</label>
            <input type="text" v-model="entity.validationData.azureApiId" class="form-input" required />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
<script>
  import { stringHasValue } from '@/utils/Utils';
  import Constants from "@/utils/Constants.js";
   
  var _defaultValidationObject = { 
    validationMethod: undefined, 
    validationData: { 
      authorityEmail: undefined, dapsIssuer: undefined, did: undefined, 
      keycloakUrl: undefined, keycloakRealm: undefined, keycloakClientId: undefined,
      azureClienId: undefined, azureFlowName: undefined, azureApiId: undefined,
    } 
  }; 

  export default {
    emits: ["update:modelValue", "onError"],
    props: {
      modelValue: { type: [Object, String], default: () => { return _defaultValidationObject } },
      validation: { type: Object, default: () => { return _defaultValidationObject } },
      authorityEmail: String
    },
    data() {
      return {
        entity: _defaultValidationObject,
        //selectedMethod: "",
        itemList: [],
        //notSet: true
        validationMethods: Constants.DataspaceValidationMethods
      }
    },
    watch: {
      /*selectedMethod: {
        immediate: true,
        handler(value) {
          this.entity["validationMethod"] = value;
        },
        deep: true
      },*/
      entity: {
        immediate: true,
        handler(value) {
          // emit value on tags change
          this.$emit("update:modelValue", value);
        },
        deep: true
      },
      modelValue: {
        immediate: true,
        handler(value) {
          // emit value on tags change
          this.fnSetModelValue(value);
        },
        deep: true
      }
    },
    mounted() {
      console.log("Mounted - ValidationMethodComponent");
      this.itemList = [];
      Object.entries(this.validationMethods).forEach((item) => {
        this.itemList.push(item[1]);
      });
      //console.log(this.itemList);
    },
    methods: {
      fnSetModelValue(value) {
        //console.log("ValidationMethodComponent - SET modelValue - ", value);
        if (stringHasValue(value["validationMethod"])) {
          this.entity = value;
        }
      },
      fnValMethodChange(){
        if (this.entity["validationMethod"] == this.validationMethods.DATASPACE_AUTHORITY
          && !stringHasValue(this.entity.validationData["authorityEmail"]))
        {
          this.entity.validationData["authorityEmail"] =  this.authorityEmail;
        }
      }
    }
  };

</script>
<style scoped>
  .form-section {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.5rem;
    background: #f0f0f0;
    padding: 0.5rem;
    border-radius: 4px;
  }
</style>

