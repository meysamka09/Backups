<template>
  <div class="max-w-4xl mx-auto">
    <!-- Header -->
    <div class="glass-card p-8 text-center mb-6">
      <div class="w-20 h-20 mx-auto bg-gradient-to-r from-blue-500 to-indigo-600 rounded-2xl flex items-center justify-center mb-4">
        <span class="text-white font-bold text-2xl">HF</span>
      </div>
      <h1 class="text-3xl font-bold text-gray-800 dark:text-white">{{ $t('about.title') }}</h1>
      <p class="text-gray-500 dark:text-gray-400 mt-2">{{ $t('about.subtitle') }}</p>
    </div>
    
    <!-- Description -->
    <div class="glass-card p-6 mb-6">
      <p class="text-gray-600 dark:text-gray-300 leading-relaxed text-center">
        {{ $t('about.description1') }}
      </p>
      <p class="text-gray-600 dark:text-gray-300 leading-relaxed text-center mt-3">
        {{ $t('about.description2') }}
      </p>
      <p class="text-gray-600 dark:text-gray-300 leading-relaxed text-center mt-3">
        {{ $t('about.description3') }}
      </p>
    </div>
    
    <!-- Features Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
      <div class="glass-card p-6 text-center">
        <div class="w-12 h-12 mx-auto bg-blue-100 dark:bg-blue-900/30 rounded-xl flex items-center justify-center mb-4">
          <svg class="w-6 h-6 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/>
          </svg>
        </div>
        <h3 class="text-lg font-bold text-gray-800 dark:text-white mb-2">{{ $t('about.fast') }}</h3>
        <p class="text-sm text-gray-500 dark:text-gray-400">{{ $t('about.fastDesc') }}</p>
      </div>
      
      <div class="glass-card p-6 text-center">
        <div class="w-12 h-12 mx-auto bg-blue-100 dark:bg-blue-900/30 rounded-xl flex items-center justify-center mb-4">
          <svg class="w-6 h-6 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"/>
          </svg>
        </div>
        <h3 class="text-lg font-bold text-gray-800 dark:text-white mb-2">{{ $t('about.secure') }}</h3>
        <p class="text-sm text-gray-500 dark:text-gray-400">{{ $t('about.secureDesc') }}</p>
      </div>
      
      <div class="glass-card p-6 text-center">
        <div class="w-12 h-12 mx-auto bg-blue-100 dark:bg-blue-900/30 rounded-xl flex items-center justify-center mb-4">
          <svg class="w-6 h-6 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 5a1 1 0 011-1h14a1 1 0 011 1v2a1 1 0 01-1 1H5a1 1 0 01-1-1V5zM4 13a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H5a1 1 0 01-1-1v-6zM16 13a1 1 0 011-1h2a1 1 0 011 1v6a1 1 0 01-1 1h-2a1 1 0 01-1-1v-6z"/>
          </svg>
        </div>
        <h3 class="text-lg font-bold text-gray-800 dark:text-white mb-2">{{ $t('about.modern') }}</h3>
        <p class="text-sm text-gray-500 dark:text-gray-400">{{ $t('about.modernDesc') }}</p>
      </div>
      
      <div class="glass-card p-6 text-center">
        <div class="w-12 h-12 mx-auto bg-blue-100 dark:bg-blue-900/30 rounded-xl flex items-center justify-center mb-4">
          <svg class="w-6 h-6 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"/>
          </svg>
        </div>
        <h3 class="text-lg font-bold text-gray-800 dark:text-white mb-2">{{ $t('about.privacy') }}</h3>
        <p class="text-sm text-gray-500 dark:text-gray-400">{{ $t('about.privacyDesc') }}</p>
      </div>
    </div>
    
    <!-- Mission & Team -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
      <div class="glass-card p-6">
        <h3 class="text-lg font-bold text-gray-800 dark:text-white mb-3 text-center">{{ $t('about.mission') }}</h3>
        <p class="text-sm text-gray-500 dark:text-gray-400 text-center">{{ $t('about.missionDesc') }}</p>
      </div>
      
      <div class="glass-card p-6">
        <h3 class="text-lg font-bold text-gray-800 dark:text-white mb-3 text-center">{{ $t('about.team') }}</h3>
        <p class="text-sm text-gray-500 dark:text-gray-400 text-center">{{ $t('about.teamDesc') }}</p>
      </div>
    </div>
    
    <!-- Contact -->
    <div class="glass-card p-6 text-center">
      <p class="text-gray-500 dark:text-gray-400">{{ $t('about.email') }}</p>
    </div>
    
    <!-- Footer -->
    <div class="text-center mt-6">
      <p class="text-xs text-gray-400 dark:text-gray-500">© 2025 HeramFlow - {{ $t('about.copyright') }}</p>
    </div>
  </div>
</template>

<script setup>
import { useI18n } from 'vue-i18n'

const { t } = useI18n()
</script>