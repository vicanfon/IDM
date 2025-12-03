<template>
  <div class="multi-select-container">
    <!-- Available Options -->
    <div class="select-panel">
      <label for="available" class="form-label">Available</label>
      <select id="available"
              multiple
              size="5"
              v-model="availableSelection"
              class="select-box">
        <option v-for="item in availableItems"
                :key="item.value"
                :value="item.value">
          {{ item.text }}
        </option>
      </select>
      <button type="button"
              class="action-btn move-btn"
              @click="addSelected"
              :disabled="!availableSelection.length">
        Add »
      </button>
    </div>

    <!-- Selected Options -->
    <div class="select-panel">
      <label for="selected" class="form-label">Selected</label>
      <select id="selected"
              multiple
              size="5"
              v-model="selectedSelection"
              class="select-box">
        <option v-for="item in selectedItems"
                :key="item.value"
                :value="item.value">
          {{ item.text }}
        </option>
      </select>
      <button type="button"
              class="action-btn move-btn"
              @click="removeSelected"
              :disabled="!selectedSelection.length">
        « Remove
      </button>
    </div>
  </div>
</template>
<script>
  import { stringHasValue, arrayHasValue } from '@/utils/Utils'
  import Constants from "@/utils/Constants.js";

  export default {
    name: 'MultiSelect',
    props: {
      modelValue: {
        type: Array,
        default: () => []
      },
      catalogUrl: {
        type: String,
        required: true
      },
      arrayProperty: {
        type: String,
        default: ''
      },
      optionValue: {
        type: String,
        default: 'value'
      },
      optionText: {
        type: String,
        default: 'text'
      }
    },
    emits: ['update:modelValue', 'onError'],
    data() {
      return {
        allItems: [],           // full list from API
        selectedItems: [],      // items currently selected
        availableSelection: [], // values chosen in the available box
        selectedSelection: []   // values chosen in the selected box
      }
    },
    computed: {
      // filter out selected from all
      availableItems() {
        const picked = new Set(this.selectedItems.map(i => i.value))
        return this.allItems.filter(item => !picked.has(item.value))
      }
    },
    watch: {
      // initialize selectedItems from v-model
      modelValue: {
        immediate: true,
        handler(val) {
          this.selectedItems = Array.isArray(val) ? [...val] : [];
        }
      },
      // reload when URL changes
      catalogUrl: {
        immediate: true,
        handler(url) {
          if (stringHasValue(url)) {
            this.loadCatalog();
          }
        }
      }
    },
    methods: {
      async loadCatalog() {
        try {
          const res = await fetch(this.$apiBase + this.catalogUrl);
          const data = await res.json();
          let raw = [];

          if (
            stringHasValue(this.arrayProperty) &&
            arrayHasValue(data[this.arrayProperty])
          ) {
            raw = data[this.arrayProperty];
          } else if (arrayHasValue(data)) {
            raw = data;
          }

          this.allItems = raw
            .map(item => ({
              value: item[this.optionValue],
              text: item[this.optionText]
            }))
            .sort((a, b) => a.text.localeCompare(b.text));
        } catch (err) {
          this.$emit('onError', 'Failed to load options', err, Constants.ToastValues.DANGER);
          console.error(err);
        }
      },

      // Move from available → selected
      addSelected() {
        this.availableSelection.forEach(val => {
          const item = this.availableItems.find(i => i.value === val);
          if (item) this.selectedItems.push(item);
        });
        this.emitUpdate();
        this.availableSelection = [];
      },

      // Move from selected → available
      removeSelected() {
        const toRemove = new Set(this.selectedSelection);
        this.selectedItems = this.selectedItems.filter(
          i => !toRemove.has(i.value));

        this.emitUpdate();
        this.selectedSelection = [];
      },

      emitUpdate() {
        this.$emit('update:modelValue', [...this.selectedItems]);
      }
    }
  }
</script>
<style scoped>
  .multi-select-container {
    display: flex;
    gap: 2rem;
  }

  .select-panel {
    flex: 1;
    display: flex;
    flex-direction: column;
  }

  .select-box {
    flex: 1;
    min-height: 200px;
    padding: 0.25rem;
    border: 1px solid var(--border-color);
    border-radius: 4px;
    margin-bottom: 0.5rem;
    overflow-y: auto;
  }

  .action-btn {
    padding: 0.5rem;
    background: var(--secondary-color);
    color: var(--text-light);
    border: none;
    border-radius: 4px;
    cursor: pointer;
  }

    .action-btn:disabled {
      background: var(--inactive-gray);
      cursor: not-allowed;
    }

  .move-btn {
    align-self: center;
    width: 100%;
  }
</style>