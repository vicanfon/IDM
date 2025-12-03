<template>
  <div v-if="loading" class="responsible-info">
    <loading-component size="medium" :show="loading"></loading-component>
  </div>
  <template v-else>
    <div v-if="hasValue" class="responsible-info">
      <h4>Dataspace Members</h4>
      <table class="credentials-table">
        <thead>
          <tr>
            <th>Name</th>
            <th>DID</th>
            <th>Responsible</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(property, index) in memberList" :key="index">
            <td> {{ property.name }} </td>
            <td> {{ property.did }} </td>
            <td> {{ property.responsible["name"] }} </td>
          </tr>
        </tbody>
      </table>
    </div>
  </template>
</template>

<script>
  import Constants from "@/utils/Constants.js";

  import { arrayHasValue, stringHasValue } from '@/utils/Utils.js';
  import LoadingComponent from "@/components/LoadingComponent.vue";

  export default {

    name: "MembersTableComponent",
    emits: ["onError"],
    components: {
      LoadingComponent
    },
    props: {
      dataspaceId: {
        type: String,
        default: ""
      },
    },
    data() {
      return {
        hasValue: false,
        loading: false,
        memberList: [],
        myDataspace: {}
      };
    },
    watch: {
      dataspaceId: {
        handler(newValue) {
          console.log("dataspaceId changed: ", newValue);
          if (stringHasValue(newValue)) {
            this.fnLoadDatabase();
          }
        },
        immediate: true
      }
    },
    methods: {
      async fnLoadDatabase() {

        this.memberList = [];
        this.hasValue = false;
        if (stringHasValue(this.dataspaceId)) {
          this.loading = true;

          this.$axios.doGet(`${this.$apiBase}/dataspaces/get/${this.dataspaceId}`)
            .then(response => {
              console.log("fnLoadDataspace - response:", response);
              this.myDataspace = response;
              this.fnLoadMembers();
            })
            .catch(error => {
              //this.fnShowToast("Unexpected error.", "Error when loading the Dataspaces information.", Constants.ToastValues.DANGER);
              this.$emit("onError", "Unexpected error.", "Error when loading the Dataspaces information.", Constants.ToastValues.ERROR);
              console.error(error);
              this.loading = false;
            });
          /*this.$axios.doGet(`${this.$apiBase}/organizations/find/dataspace/${this.dataspaceId}`)
            .then(response => {
              //console.log(response);
              if (arrayHasValue(response)) {
                this.hasValue = true;
                this.memberList = response;
              }
              this.loading = false;

            })
            .catch(error => {
              //this.fnShowToast("Unexpected error.", "Error when getting 'dataspace' members.", Constants.ToastValues.DANGER);

              console.error(error);
              this.loading = false;
            });
            */
        }
      },
      fnLoadMembers() {

        var url = `${this.$apiBase}/organizations/list`;
        console.log("Get from: ", url);

        this.$axios.doPost(url, this.myDataspace["memberList"])
          .then(response => {
            //console.log("fnLoadMembershipRequests:", response);
            if (arrayHasValue(response)) {
              this.hasValue = true;
              this.memberList = response;
            }
            this.loading = false;
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when loading the available Dataspaces.", Constants.ToastValues.DANGER);
            console.error(error.response);
            this.loading = false;
          });
      }
    }
  };
</script>

<style scoped>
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

  .credentials-table {
    width: 100%;
    border-collapse: collapse;
    border: solid 1px var(--primary-color);
  }

    .credentials-table th {
      background-color: var(--primary-color);
      color: white;
    }

    .credentials-table th, .credentials-table td {
      padding: 0.5rem;
      text-align: left;
    }

    .credentials-table td {
      border-left: solid 1px var(--primary-color);
      border-right: solid 1px var(--primary-color);
      border-bottom: solid 1px var(--primary-color);
      background-color: white;
      /*padding: 1.5rem;*/
    }

  .description {
    color: #666;
    line-height: 1.6;
    margin-bottom: 1rem;
  }
</style>
