/** @type {import('next').NextConfig} */
const nextConfig = {
  // reactStrictMode: true,
  // In production, the root vercel.json routes /api/* to the Python service. Locally, proxy to
  // uvicorn instead
  rewrites: async () => {
    if (process.env.NODE_ENV !== 'development') {
      return [];
    }
    return [
      {
        source: '/api/:path*',
        destination: 'http://localhost:8000/api/:path*'
      }
    ];
  }
};

module.exports = nextConfig;
