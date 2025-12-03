<template>
  <div v-if="visible">
    <div class="bubble-overlay">
      <div class="bubble-header">
        <p class="bubble-title">Improve the description with the following text:</p>
        <button @click="fnClose" class="close-btn">&times;</button>
      </div>
      <div class="bubble-content">
        <p class="small-text">{{ text }}</p>
      </div>
      <div class="text-right">
        <!--<span class="small-link" @click="fnAccept">Accept</span>-->
        <span class="small-link error" @click="$emit('onIgnoreAll')">Ignore</span>
        <span class="small-link secondary-color" @click="fnClose">Close</span>
        <!--<span class="small-link error" @click="$emit('onIgnoreAll')">Ignore All</span>-->
      </div>
      </div>
    </div>
  </template>

  <script>
  export default {
    props: {
      visible: Boolean,
      text: {
        type: String,
        default: ""
      }
    },
      emits: ["onError", "onCloseBubble", "onAccept", "onIgnore", "onIgnoreAll"],
    methods: {
      fnClose() {
        this.$emit("onCloseBubble");
      },
      fnAccept() {
        this.$emit('onAccept');
        this.$emit('onIgnoreAll');
      }
    }
  };
  </script>

  <style scoped>
    .bubble-overlay {
      position: absolute;
      background-color: var(--secondary-color);
      filter: brightness(110%);
      padding: 0.5rem;
      border-radius: 8px;
      z-index: 1000;
      /*box-shadow: 0 0.125rem 0.5rem rgba(0, 0, 0, .3), 0 0.0625rem 0.125rem rgba(0, 0, 0, .2);*/
      box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
      margin-top: 15px;
      width: 92%;
    }

      .bubble-overlay::before {
        position: absolute;
        /*top: 0;*/
        width: 0;
        height: 0;
        content: "";
        bottom: 100%;
        left: 1.5em; /* offset should move with padding of parent */
        border-top: 0;
        /* looks */
        filter: drop-shadow(0 -0.0625rem 0.0625rem rgba(0, 0, 0, .1));
        /*box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);*/
        display: block;
        border: .75rem solid transparent;
        border-bottom-color: var(--secondary-color);
      }

    .bubble-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .bubble-title{
    }
    .close-content {
      display: flex;
      align-items: end;
      gap: 10px;
    }
    .bubble-content {
      margin: 0.25rem;
      display: flex;
      align-items: center;
      gap: 10px;
      background-color: white;
      padding: 0.25rem;
      border-radius: 4px;
    }

    .bubble-content p {
      max-height: 8rem;
      overflow-y: auto;
    }
    .close-btn {
      background-color: var(--secondary-color);
      border: none;
      line-height: 1rem;
      font-size: 1.5rem;
      cursor: pointer;
      vertical-align: text-top;
      border-radius: 4px;
      margin-top: -1rem;
    }
      .close-btn:hover {
        filter: brightness(110%);
      }
    .small-text {
      font-size: smaller;
    }
    .small-link {
      font-size: smaller;
      cursor: pointer;
      display: inline-block;
      margin-top: 0.25rem;
      margin-left: 0.25rem;
      border: none;
      border-radius: 6px;
      background: var(--action-button);
      filter: brightness(90%);
      padding: 0.25rem;
    }
      .small-link:hover {
        text-decoration: underline;
        /*background: var(--action-button-hover);*/
        filter: brightness(80%);
      }
      .small-link.error {
        background: var(--error-color);
      }
        .small-link.error:hover {
          text-decoration: underline;
        }
      .text-right {
      text-align: right;
    }
    .secondary-color {
      background: var(--secondary-button);
    }

  </style>

