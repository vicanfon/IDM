// Constants
const MAX_KEY_LENGTH = 128;
const MAX_VALUE_LENGTH = 256;

// Regex pattern
const validTagKeyValue = /^[a-zA-Z0-9\-+\-._:/@ =]+$/; // Defines the allowed characters (alphanumeric and space)

// Custom error classes (optional, for clarity)
class InvalidTagKeyError extends Error {
  constructor(message) {
    super(message);
    this.name = 'InvalidTagKeyError';
  }
}

class InvalidTagValueError extends Error {
  constructor(message) {
    super(message);
    this.name = 'InvalidTagValueError';
  }
}

// Validation functions
export function checkKey(key) {
  if (key.length === 0) {
    throw new InvalidTagKeyError('Tag key cannot be empty');
  }

  if (key.length > MAX_KEY_LENGTH || !validTagKeyValue.test(key)) {
    throw new InvalidTagKeyError('Invalid tag key format or length');
  }
}

export function checkValue(value) {
  if (value !== '') {
    if (value.length > MAX_VALUE_LENGTH || !validTagKeyValue.test(value)) {
      throw new InvalidTagValueError('Invalid tag value format or length');
    }
  }
}

export function cleanValue(value) {
  if (value !== '') {
    const regex = new RegExp(/[^a-zA-Z0-9\-.+_:/@ =]/, 'g'); // Matches any character NOT in allowedCharacters, globally
    var cleanedString = value.replace(regex, '');

    if (cleanedString.length > MAX_VALUE_LENGTH) {
      return cleanedString.substring(0, MAX_VALUE_LENGTH);
    }
    return cleanedString;
  }
}

