import axios from 'axios';

// CRA substitutes this value at build time. In production this must be the
// Django API origin, never the Cloudflare Worker frontend origin.
// Keep the API path here so individual requests only specify their endpoint.
const API_ORIGIN = (
  process.env.REACT_APP_API_BASE_URL || 'http://localhost:8000'
).replace(/\/$/, '');

axios.defaults.baseURL = `${API_ORIGIN}/api`;

