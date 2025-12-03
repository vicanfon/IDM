<template>
  <template v-if="fnStringHasValue(dataspaceId)">
    <!-- Validation Method Specific Fields -->
    <div class="form-group">
      <label v-if="validation.validationMethod.$error" class="form-label bold text-red-600 text-sm">Validation Method is required.</label>
      <label v-else class="form-label bold">Dataspace Validation Method</label>
      <label v-if="validationMethod != undefined" class="form-label margin-top-1rem">{{ fnValidationMethodLabel(validationMethod) }}</label>
      <label v-else class="form-label margin-top-1rem text-red-600">{{ fnValidationMethodLabel(validationMethod) }}</label>
    </div>

    <div v-if="validationMethod === validationMethods.DATASPACE_AUTHORITY.value" class="form-group">
      <label class="form-label bold">Dataspace Authority Email</label>
      <label class="form-label margin-top-1rem">{{ entity.authorityEmail }}</label>
    </div>

    <div v-if="validationMethod === validationMethods.DAPS.value" class="form-group text-area-group">
      <label v-if="validation.validationData.datToken.$error" class="form-label bold text-red-600 text-sm">Client assertion JWT is required.</label>
      <label v-else class="form-label bold">Client assertion JWT</label>
      <textarea v-model="entity.datToken" class="form-input" rows="3" required></textarea>
    </div>

    <div v-if="validationMethod === validationMethods.DID.value" class="form-group">
      <label v-if="validation.validationData.did.$error" class="form-label bold text-red-600 text-sm">Organization DID is required.</label>
      <label v-else class="form-label bold">Organization DID</label>
      <input type="text" v-model="entity.did" class="form-input" required />
    </div>

    <div v-if="[validationMethods.KEYCLOAK.value, validationMethods.AZURE_AD_B2C.value].includes(validationMethod)">
      <!--
    <div class="form-group">
      <label v-if="validation.validationData.keycloakUser.$error" class="form-label bold text-red-600 text-sm">Keycloak User is required.</label>
      <label v-else class="form-label bold">Keycloak User</label>
      <input type="text" v-model="entity.keycloakUser" class="form-input" required />
    </div>
    <div class="form-group">
      <label v-if="validation.validationData.keycloakPassword.$error" class="form-label bold text-red-600 text-sm">Keycloack Password is required.</label>
      <label v-else class="form-label bold">Keycloack Password</label>
      <input type="password" v-model="entity.keycloakPassword" class="form-input" required />
    </div> -->
    </div>
  </template>
</template>
<script>
  import { stringHasValue } from '@/utils/Utils';
  import Constants from "@/utils/Constants.js";

  const _validationDataTemplate = {
    authorityEmail: undefined,
    //keycloakPassword: undefined,
    //keycloakUser: undefined,
    did: undefined,
    datToken: undefined
  };

  export default {
    props: {
      modelValue: {
        type: [Object, String], default: () => {
          return _validationDataTemplate;
        }
      },
      validation: Object, default: () => {
        return {
          validationMethod: {},
          //validationData: { keycloakPassword: undefined, keycloakUser: undefined, companyDid: undefined, datToken: undefined }
          validationData: _validationDataTemplate
        }
      },
      validationMethod: String,
      authorityEmail: String,
      dataspaceId: String
    },
    emits: ["update:modelValue", "onError"],
    data() {
      return {
        entity: this.fnSetModelValue(this.modelValue),
        validationMethods: Constants.DataspaceValidationMethods
      }
    },
    watch: {
      entity: {
        immediate: true,
        handler(value) {
          // emit value on tags change
          this.$emit("update:modelValue", value);
        },
        deep: true
      },
      validationMethod: {
        immediate: true,
        handler(value) {
          // emit value on tags change
          this.entity.validationMethod = value;
        },
        deep: true
      },
      authorityEmail: {
        immediate: true,
        handler(value) {
          // emit value on tags change
          this.entity.authorityEmail = value;
        },
        deep: true
      }
    },
    mounted() {
      console.log("CompanyValidationMethod - mounted.");
    },
    methods: {
      fnSetModelValue(value) {
        //console.log("set modelValue - ", value);
        if (value && stringHasValue(value["validationMethod"])) {
          return value;
        }
        else {
          return _validationDataTemplate; // { authorityEmail: undefined, companyDid: undefined, datToken: undefined };
        }
      },
      fnValidationMethodLabel(method) {
        //console.log("method: ", method);
        if (stringHasValue(method)) {
          method = method.toUpperCase().replaceAll("-", "_");
          // console.log("METHOD: ", method);
          if (method && this.validationMethods[method]) {
            return this.validationMethods[method].text;
          }
        }
        return "Validation method was not configured or dataspace not selected.";
      },
      fnStringHasValue(value) {
        console.log("value: ", value);
        return stringHasValue(value);
      }
    }
  };

</script>
<style scoped>
  .form-group {
    grid-column: span 1;
  }

</style>

