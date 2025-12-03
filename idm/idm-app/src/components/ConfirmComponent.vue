<template>
  <div v-if="visible"
       ref="confirmWindow"
       class="confirm-popup"
        :style="{ top: `${position.top}px`, left: `${position.left}px` }"
       >
    <h4 class="title">{{ message }}</h4>
    <p>{{ fileName }}</p>
    <div class="buttons">
      <button @click.prevent="fnOk">Yes</button>
      <button @click.prevent="fnCancel">No</button>
    </div>
  </div>
</template>
<script>
  export default {
    name: "ConfirmComponent",
    emits: ["onClose", "onConfirm", "onCancel"],
    props: {
      visible: Boolean,
      message: String,
      htmlParentId: String,
      fileName: String
    },
    data: function () {
      return {
        position: { top: 0, left: 0 },
      };
    },
    watch: {
      visible: function (val) {
        console.log(val);
        if (val == true) {
          // Focus on the confirm window for keyboard events
          this.fnShow();

          document.addEventListener('keydown', this.fnKeydown);
          //document.addEventListener('click', this.fnCancel);
          document.addEventListener('click', this.handleClickOutside)
        }
        else {
          // Remove window for keyboard events
          document.removeEventListener('keydown', this.fnKeydown);
          document.removeEventListener('click', this.handleClickOutside);
        }
      }
    },
    methods: {
      handleClickOutside(event) {
        console.log("handleClickOutside", event);
        if (!this.$el.contains(event.target) && event.target.id != this.htmlParentId ) {
          //this.inputFocus = false;
          this.fnCancel();
        }
      },
    fnClose() {
      this.$emit("onClose");
    },
    fnOk() {
      this.$emit("onConfirm");
    },
    fnCancel() {
      this.$emit("onCancel");
    },
    fnKeydown(event) {
      if (event.key === 'Escape' || event.key === 'Esc') {
        console.log('Escape key was pressed!');
        // Add your logic here, e.g., close a modal or stop an action
        this.$emit("onCancel");
      }
    },
    fnShow() {
      var parentElement = document.getElementById(this.htmlParentId);

      var x = parentElement.clientLeft + parentElement.clientWidth + parentElement.offsetLeft - 250;
      var y = parentElement.clientTop + parentElement.clientHeight + parentElement.offsetTop;
      console.log("parentElement: ", parentElement);

      this.position = { top: y, left: x };

      this.fnScrollToView();
    },
    fnScrollToView() {
      //console.log(this.$refs);
      if (this.$refs["confirmWindow"] != undefined) {
        this.$refs.confirmWindow.scrollIntoView({
          behavior: 'smooth', // Smooth scrolling animation
          block: 'nearest',   // Scroll to the nearest edge of the viewport
          inline: 'nearest'   // Align horizontally to the nearest edge
        });
      }
      else {
        setTimeout(this.fnScrollToView, 100);
      }
    }
  }
  };
</script>

<style scoped>
  .confirm-popup {
    position: absolute;
    background: white;
    border: 1px solid #ccc;
    padding: 12px;
    border-radius: 6px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.2);
    z-index: 1000;
    width: 250px;
    text-align: center;
  }

  .confirm-popup p {
    margin: 0 0 10px 0;
  }

  .buttons {
    /*display: flex;
    justify-content: space-between;*/
    display: block;
    margin: 0 auto;
  }

  .buttons:hover {
    filter: brightness(115%);
  }

  button {
    padding: 6px 12px;
    border: none;
    border-radius: 4px;
    cursor: pointer;
  }

  button:first-child {
    background-color: var(--error-bg-color);
    color: white;
    margin-right: 0.25rem;
  }

  button:last-child {
    background-color: #bdc3c7;
    margin-left: 0.25rem;
  }
  .title {
    color: var(--primary-color);
  }
</style>