<template>
  <div class="modal-overlay" v-if="visible">
    <div class="modal-content">
      <div class="modal-header">
        <h3>{{ title }}</h3>
        <button class="close-btn" @click="close">&times;</button>
      </div>
      <div class="modal-body">
        <div class="progress-container">
          <div v-for="(step, index) in steps"
               :key="index"
               class="progress-step">
            <!--<span v-if="step.status.toLowerCase() == 'working'" class="loader"></span>-->
            <span v-if="step.status.toLowerCase() == progressStatus.WORKING" class="loader"></span>
            <div v-else class="tooltip-wrapper">
              <div class="step-circle"
                   :class="step.status.toLowerCase()">
                <span v-if="step.status.toLowerCase() == progressStatus.FINISHED" class="fa fa-check fa-lg"></span>
                <span v-else-if="step.status.toLowerCase() == progressStatus.ERROR" class="fa fa-close fa-lg"></span>
                <span v-else class="fa fa-lock fa-lg"></span>
              </div>
              <div class="tooltip" :class="step.status.toLowerCase()" v-html="step.tooltip"></div>
            </div>
            <div class="step-label">{{ step.label }}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
<script>
  import Constants from "@/utils/Constants.js";

  export default {
    name: "StepProgressModalComponent",
    emits: ["onClose"],
    props: {
      title: {
        type: String,
        default: "Progress..."
      },
      visible: {
        type: Boolean,
        default: false,
      },
      statuses: {
        type: Array,
        default: () =>
          [
            Constants.StepProgressStatus.PENDING,
            Constants.StepProgressStatus.PENDING,
            Constants.StepProgressStatus.PENDING
          ],
      },
    },
    data() {
      return {
        progressStatus: Constants.StepProgressStatus
      }
    },
    computed: {
      steps() {
        const labels = [
          "Saving Company Data",
          "Validating Method",
          // "Linking to Dataspace",
          "Creating Credentials",
        ];
        return labels.map((label, i) => ({
          label,
          status: (this.statuses[i] ? this.statuses[i]["status"] || Constants.StepProgressStatus.PENDING : Constants.StepProgressStatus.PENDING),
          tooltip: (this.statuses[i] ? this.statuses[i]["tooltip"] || "Pending..." : "Pending...")
        }));
      },
    },
    methods: {
      close() {
        this.$emit("onClose");
      }
    },
  };
</script>

<style scoped>
  .loader {
    width: 40px;
    height: 40px;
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

  .progress-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 1rem;
    gap: 1rem;
    flex-wrap: wrap;
  }

  .progress-step {
    display: flex;
    flex-direction: column;
    align-items: center;
    width: 120px;
  }

  .tooltip-wrapper {
    position: relative;
    display: inline-block;
  }

  .step-circle {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    font-weight: bold;
    font-size: 1rem;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 0.5rem;
    transition: all 0.3s ease;
    color: white;
    cursor: default;
  }

  /* Tooltip styles */
  .tooltip {
    visibility: hidden;
    /*background-color: var(--accent-color);
    background-color: var(--error-color);*/
    color: var(--text-light);
    text-align: center;
    padding: 0.4rem 0.6rem;
    border-radius: 4px;
    position: absolute;
    z-index: 10;
    bottom: 125%; /* Position above the circle */
    left: 50%;
    transform: translateX(-50%);
    opacity: 0;
    transition: opacity 0.3s ease;
    white-space: nowrap;
    font-size: 0.75rem;
  }

  .tooltip-wrapper:hover .tooltip {
    visibility: visible;
    opacity: 1;
  }

  .step-label {
    text-align: center;
    font-size: 0.85rem;
    color: var(--text-dark);
    height:2rem;
  }

  /* Status styles */
  .step-circle.pending, .tooltip.pending {
    background: var(--inactive-gray);
  }

  .step-circle.working, .tooltip.working {
    background: var(--warning-color);
  }

  .step-circle.finished, .tooltip.finished{
    background: var(--success-color);
  }

  .step-circle.error, .tooltip.error {
    background: var(--error-color);
  }
</style>

