<template>
  <div class="section-container">
    <div class="collaboration-section">
      <h2 class="section-title">DS2 data transfer tester.</h2>
      <div v-if="loading">
        <loading-component size="big" :show="loading"></loading-component>
      </div>
      <iframe v-else class="iframe-class"
              :src="frameUrl"
              :key="frameUpdate"
              title="Data Tester"
              frameborder="0">
      </iframe>
      <div>
        <button type="button" class="secondary-btn" @click="fnBack">Back</button>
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

  import { stringHasValue } from '@/utils/Utils';
  import { userService } from "@/services/UserService.js";

  import Constants from "@/utils/Constants.js";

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
        loading: false,
        frameUrl: undefined,
        frameUpdate: false,
        toast: {
          show: false,
          title: "",
          message: "",
          severity: ""
        },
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
      //window.onresize => () { this.fnSetHeight(); };
      if (this.kUser && this.kUser["authenticated"]) {
        this.fnLoad();
      }
    },
    unmounted() {
      // window.onresize = undefined;
    },
    methods: {
      async fnLoad() {
        this.loading = true;
        // Load dataspace from API
        userService.getUser(this.$apiBase).then(user => {
          this.currentUser = user;
          if (user && stringHasValue(user["organizationId"])) {

            this.$axios.doGet(`${this.$apiBase}/organizations/get/${user["organizationId"]}`)
              .then(response => {
                console.log(response);
                this.organization = response;
                // Load dataspace from API
                //this.frameUrl = "http://localhost:8080/validator?did=" + this.organization["did"];
                this.frameUrl = `${this.$webValidator}?did=${this.organization["did"]}&iframe=true`;
                console.log(this.frameUrl);
                this.iframeUpdate = !this.iframeUpdate;
                this.loading = false;
              })
              .catch(error => {
                this.fnShowToast("Unexpected error.", "Error when loading the Organization information.", Constants.ToastValues.DANGER);
                console.error(error.response);
                this.loading = false;
              });
          }
          else {
            this.fnShowToast("Unexpected error.", "User is not associated with an Organization.", Constants.ToastValues.WARNING);
            this.loading = false;
          }
        }).catch(error => {
          this.fnShowToast("Unexpected error.", "Error when loading 'User' data.", Constants.ToastValues.DANGER);
          console.error(error);
          this.loading = false;
        });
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
      fnBack() {
        this.$router.push({ name: 'request-credentials' });
      }
    }
  }
</script>

<style scoped>
  .collaboration-section {
    height: 70vh;
    min-height: 500px;
  }
</style>
