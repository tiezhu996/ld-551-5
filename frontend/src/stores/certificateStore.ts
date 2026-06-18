import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { Certificate } from '@/types/certificate'
import request from '@/utils/request'

export const useCertificateStore = defineStore('certificate', () => {
  const certificates = ref<Certificate[]>([])
  const certificate = ref<Certificate | null>(null)
  const loading = ref(false)

  async function fetchCertificates() {
    loading.value = true
    try {
      certificates.value = await request.get<unknown, Certificate[]>('/certificates')
    } finally {
      loading.value = false
    }
  }

  async function fetchCertificate(id: number) {
    loading.value = true
    try {
      certificate.value = await request.get<unknown, Certificate>(`/certificates/${id}`)
      return certificate.value
    } finally {
      loading.value = false
    }
  }

  return { certificates, certificate, loading, fetchCertificates, fetchCertificate }
})
