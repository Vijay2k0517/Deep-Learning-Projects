import { NextResponse } from 'next/server'

// Backend API URL
const BACKEND_URL = process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000'

// Helper function to handle CORS
function handleCORS(response) {
  response.headers.set('Access-Control-Allow-Origin', '*')
  response.headers.set('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
  response.headers.set('Access-Control-Allow-Headers', 'Content-Type, Authorization')
  response.headers.set('Access-Control-Allow-Credentials', 'true')
  return response
}

// OPTIONS handler for CORS
export async function OPTIONS() {
  return handleCORS(new NextResponse(null, { status: 200 }))
}

// Route handler function - proxy to backend
async function handleRoute(request, { params }) {
  const { path = [] } = params
  const route = path.join('/')
  const method = request.method

  try {
    // Proxy all requests to FastAPI backend
    const backendUrl = `${BACKEND_URL}/api/${route}`
    
    const options = {
      method,
      headers: {
        'Content-Type': 'application/json',
      },
    }

    // Add body for POST, PUT, PATCH requests
    if (['POST', 'PUT', 'PATCH'].includes(method)) {
      const body = await request.json()
      options.body = JSON.stringify(body)
    }

    const response = await fetch(backendUrl, options)
    const data = await response.json()

    return handleCORS(NextResponse.json(data, { status: response.status }))
  } catch (error) {
    console.error('API Error:', error)
    return handleCORS(NextResponse.json(
      { error: "Failed to connect to backend" }, 
      { status: 500 }
    ))
  }
}

// Export all HTTP methods
export const GET = handleRoute
export const POST = handleRoute
export const PUT = handleRoute
export const DELETE = handleRoute
export const PATCH = handleRoute