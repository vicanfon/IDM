/**
 * @returns true if value is null or undefined
 */
export function isNullOrUndefined(val) {
  return val === null || val === undefined;
}

/**
 * @returns true if val is a non‐empty, non‐whitespace string
 */
export function stringHasValue(val) {
  return typeof val === 'string' && val.trim().length > 0;
}

/**
 * @returns true if arr is an Array with at least one element
 */
export function arrayHasValue(arr) {
  return Array.isArray(arr) && arr.length > 0;
}

/**
 * @returns true if val is a finite number
 */
export function numberIsValid(val) {
  return typeof val === 'number' && Number.isFinite(val);
}

/**
 * Safely parses val into a float.
 * @param val – anything parseable by parseFloat
 * @param defaultValue – returned if parse fails (default: NaN)
 */
export function tryParseFloat(val, defaultValue = NaN) {
  const num = parseFloat(val);
  return Number.isFinite(num) ? num : defaultValue;
}

/**
 * Safely parses val into an integer (base 10).
 * @param val – anything parseable by parseInt
 * @param defaultValue – returned if parse fails (default: NaN)
 */
export function tryParseInt(val, defaultValue = NaN) {
  const num = parseInt(val, 10);
  return Number.isInteger(num) ? num : defaultValue;
}

/**
 * Validates an email string against RFC‐compliant regex.
 * @returns true if email is a non‐empty string matching pattern
 */
export function isEmailValid(email) {
  if (!stringHasValue(email)) return false;
  const regex =
    /^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)*$/;
  return regex.test(email);
}

/**
 * Capitalizes first letter and inserts spaces in camelCase.
 */
export function capitalizeFirstLetter(text) {
  if (!stringHasValue(text)) return '';
  // Insert space between camelCase boundaries, then uppercase first char
  return (
    text
      .replace(/([a-z])([A-Z])/g, '$1 $2')
      .replace(/^./, (char) => char.toUpperCase())
  );
}

/**
 * Interprets various truthy values.
 * Accepts booleans, 1, “true”, “t”, “y”, “yes” (case‐insensitive).
 */
export function valueIsTrue(val) {
  if (typeof val === 'string') {
    val = val.trim().toLowerCase();
  }
  return (
    val === true ||
    val === 1 ||
    ['true', 't', 'y', 'yes', '1'].includes(val)
  );
}

/**
 * Formats a timestamp or Date into a localized string.
 * Returns empty string on invalid input.
 */
export function formatDateToLocale(timestamp, options, locales) {
  if (isNullOrUndefined(timestamp)) return '';
  if (locales === undefined) locales = navigator.language;
  const date = timestamp instanceof Date ? timestamp : new Date(timestamp);
  if (isNaN(date)) return '';
  return date.toLocaleString(locales, options);
}

/**
 * Recursively searches an object for the first occurrence of targetKey.
 * @returns the value or undefined if not found
 */
export function findProperty(obj, targetKey) {
  if (typeof obj !== 'object' || obj == null) return undefined;
  if (Object.prototype.hasOwnProperty.call(obj, targetKey)) {
    return obj[targetKey];
  }
  for (const key in obj) {
    const found = findProperty(obj[key], targetKey);
    if (found !== undefined) return found;
  }
  return undefined;
}

export function formatFileSize(bytes) {
  const units = ['B', 'KB', 'MB', 'GB', 'TB', 'PB'];
  let i = 0;

  while (bytes >= 1024 && i < units.length - 1) {
    bytes /= 1024;
    i++;
  }

  const formatted = parseFloat(bytes.toFixed(2)).toString();// Two significant digits
  //const formatted = Math.round(bytes);

  return `${formatted} ${units[i]}`;
}
