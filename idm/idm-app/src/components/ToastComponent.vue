<template>
  <div v-if="display" class="toast" :class="severity">
    <h4>{{ title }}</h4>
    <button class="close-button" @click="fnClose">&times;</button>
    <p  v-html="message"></p>
  </div>

</template>
<script>
  export default {
    name: "ToastComponent",
    emits: ["onClose"],
    props: {
      show: Boolean,
      title: String,
      message: String,
      severity: String
    },
    data: function () {
      return {
        display: false
      };
    },
    watch: {
      show: function (val) {
        console.log("Open Toast - " + this.show.toString());
        if (val == true) {
          setTimeout(this.fnClose, 5000);
        }
        this.display = val;
      }
    },
    methods: {
      fnClose() {
        this.display = false;
        this.$emit("onClose");
      }
    }
  };
</script>
<style>
  .toast {
    visibility: hidden;
    min-width: 250px;
    max-width: 500px;
    text-align: center;
    border-radius: 5px;
    padding: 15px;
    position: fixed;
    z-index: 1;
    top: 20px; /* Move to the top */
    right: 20px; /* Align to the right */
    font-size: 16px;
    transition: opacity 0.5s, visibility 0.5s, top 0.5s ease-in-out;
    opacity: 0;
  }

    .toast p {
      margin-top: 0.5rem;
      margin-bottom: 0.5rem;
      padding: 0.5rem;
    }

    .toast.info {
      visibility: visible;
      opacity: 1;
      top: 50px; /* Animate slightly downwards */
      z-index: 1005;
      background-color: var(--secondary-color);
      color: var(--text-light);
    }

    .toast.danger {
      visibility: visible;
      opacity: 1;
      top: 50px; /* Animate slightly downwards */
      z-index: 1005;
      background-color: var(--error-color);
      color: var(--text-light);
    }

    .toast.warn {
      visibility: visible;
      opacity: 1;
      top: 50px; /* Animate slightly downwards */
      z-index: 1005;
      background-color: var(--warning-color);
      color: var(--text-dark);
    }

    .toast .close-button {
      position: absolute; /* Makes the button stay at the top-right */
      top: 10px; /* Adjusts distance from the top edge */
      right: 10px; /* Adjusts distance from the right edge */
      background: none;
      border: none;
      color: var(--text-light);
      font-size: 18px;
      cursor: pointer;
    }

      .toast .close-button:hover {
        color: var(--success-color);
      }
</style>
