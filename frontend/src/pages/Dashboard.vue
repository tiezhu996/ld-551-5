<template>
  <section class="page">
    <div class="page-title">
      <h1>学习仪表盘</h1>
      <el-button type="primary" @click="$router.push('/dashboard/certificates')">
        <el-icon style="margin-right: 6px"><Trophy /></el-icon>
        我的证书 ({{ certificateCount }})
      </el-button>
    </div>
    <div class="stats">
      <div class="stat-card" @click="$router.push('/dashboard/certificates')" style="cursor: pointer">
        <div class="stat-icon trophy">
          <el-icon :size="28"><Trophy /></el-icon>
        </div>
        <div>
          <p class="stat-label">已获得证书</p>
          <p class="stat-value">{{ certificateCount }}</p>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">
          <el-icon :size="28"><Reading /></el-icon>
        </div>
        <div>
          <p class="stat-label">已注册课程</p>
          <p class="stat-value">{{ enrollments.length }}</p>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon progress">
          <el-icon :size="28"><TrendCharts /></el-icon>
        </div>
        <div>
          <p class="stat-label">总学习进度</p>
          <p class="stat-value">{{ averageProgress }}<small>%</small></p>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon success">
          <el-icon :size="28"><CircleCheck /></el-icon>
        </div>
        <div>
          <p class="stat-label">已完成课程</p>
          <p class="stat-value">{{ completedCount }}</p>
        </div>
      </div>
    </div>
    <h2>我的课程</h2>
    <div class="grid">
      <CourseCard v-for="item in enrollments" :key="item.id" :course="item.course!" :progress="item.progress" />
    </div>
  </section>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { Trophy, Reading, TrendCharts, CircleCheck } from '@element-plus/icons-vue'
import CourseCard from '@/components/CourseCard.vue'
import { useEnrollmentStore } from '@/stores/enrollmentStore'
import { useCertificateStore } from '@/stores/certificateStore'

const enrollmentStore = useEnrollmentStore()
const certificateStore = useCertificateStore()
const enrollments = computed(() => enrollmentStore.enrollments)
const averageProgress = computed(() => {
  if (!enrollments.value.length) return 0
  return Math.round(enrollments.value.reduce((sum, item) => sum + item.progress, 0) / enrollments.value.length)
})
const completedCount = computed(() => enrollments.value.filter((item) => item.progress >= 100).length)
const certificateCount = computed(() => certificateStore.certificates.length)

onMounted(async () => {
  await Promise.all([enrollmentStore.fetchEnrollments(), certificateStore.fetchCertificates()])
})
</script>

<style scoped>
.stats {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  margin-bottom: 24px;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: 16px;
  background: #fff;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  padding: 20px;
  transition: box-shadow 0.2s;
}

.stat-card:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.stat-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 56px;
  height: 56px;
  border-radius: 12px;
  background: #eff6ff;
  color: #2563eb;
}

.stat-icon.trophy {
  background: #fef3c7;
  color: #d97706;
}

.stat-icon.progress {
  background: #ecfdf5;
  color: #059669;
}

.stat-icon.success {
  background: #fce7f3;
  color: #db2777;
}

.stat-label {
  margin: 0 0 4px;
  font-size: 13px;
  color: #6b7280;
}

.stat-value {
  margin: 0;
  font-size: 28px;
  font-weight: 700;
  color: #111827;
}

.stat-value small {
  font-size: 16px;
  font-weight: 500;
}
</style>
