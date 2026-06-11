import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  async rewrites() {
    return [
      {
        source: '/_/backend/:path*',
        destination: process.env.NODE_ENV === 'development' 
          ? 'http://127.0.0.1:8000/:path*'
          : '/_/backend/:path*'
      }
    ]
  }
};

export default nextConfig;
