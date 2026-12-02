<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

// URL de tu API
const API_URL = 'http://localhost:5218/empleados'

const empleados = ref([])
const cargando = ref(false)
const mensaje = ref('')
const modoEdicion = ref(false)
const empleadoEditandoId = ref(null)

// Formulario
const formulario = ref({
  nombre: '',
  apellido: '',
  puesto: '',
  salario: ''
})

// Cargar todos los empleados
const cargarEmpleados = async () => {
  cargando.value = true
  try {
    const response = await axios.get(API_URL)
    empleados.value = response.data
  } catch (error) {
    mensaje.value = 'Error al cargar empleados. ¿Está corriendo la API?'
    console.error(error)
  } finally {
    cargando.value = false
  }
}

// Crear o Actualizar
const guardarEmpleado = async () => {
  if (!formulario.value.nombre || !formulario.value.apellido) {
    mensaje.value = 'Nombre y apellido son obligatorios'
    return
  }

  try {
    if (modoEdicion.value) {
      // Actualizar
      await axios.put(`${API_URL}/${empleadoEditandoId.value}`, {
        id: empleadoEditandoId.value,
        nombre: formulario.value.nombre,
        apellido: formulario.value.apellido,
        puesto: formulario.value.puesto,
        salario: Number(formulario.value.salario)
      })
      mensaje.value = 'Empleado actualizado correctamente'
    } else {
      // Crear
      await axios.post(API_URL, {
        nombre: formulario.value.nombre,
        apellido: formulario.value.apellido,
        puesto: formulario.value.puesto,
        salario: Number(formulario.value.salario)
      })
      mensaje.value = 'Empleado creado correctamente'
    }

    limpiarFormulario()
    await cargarEmpleados()
  } catch (error) {
    mensaje.value = 'Error al guardar el empleado'
    console.error(error)
  }
}

// Editar
const editarEmpleado = (empleado) => {
  modoEdicion.value = true
  empleadoEditandoId.value = empleado.id
  formulario.value = {
    nombre: empleado.nombre,
    apellido: empleado.apellido,
    puesto: empleado.puesto,
    salario: empleado.salario
  }
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// Eliminar
const eliminarEmpleado = async (id) => {
  if (!confirm('¿Estás seguro de eliminar este empleado?')) return

  try {
    await axios.delete(`${API_URL}/${id}`)
    mensaje.value = 'Empleado eliminado'
    await cargarEmpleados()
  } catch (error) {
    mensaje.value = 'Error al eliminar'
    console.error(error)
  }
}

// Limpiar formulario
const limpiarFormulario = () => {
  formulario.value = {
    nombre: '',
    apellido: '',
    puesto: '',
    salario: ''
  }
  modoEdicion.value = false
  empleadoEditandoId.value = null
}

// Cargar al iniciar
onMounted(() => {
  cargarEmpleados()
})
</script>

<template>
  <div class="min-h-screen bg-gradient-to-br from-indigo-100 via-purple-50 to-pink-100 py-10 px-4">
    <div class="max-w-5xl mx-auto">

      <!-- Título -->
      <div class="text-center mb-10">
        <h1 class="text-4xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-purple-600">
          Gestión de Empleados
        </h1>
        <p class="text-gray-600 mt-2">Vue.js + Minimal APIs + Dapper</p>
      </div>

      <!-- Mensaje de estado -->
      <div v-if="mensaje" class="mb-6 p-4 rounded-2xl text-center font-medium"
           :class="mensaje.includes('Error') ? 'bg-red-100 text-red-700' : 'bg-green-100 text-green-700'">
        {{ mensaje }}
      </div>

      <!-- Formulario -->
      <div class="bg-white rounded-3xl shadow-xl p-8 mb-10 border border-indigo-100">
        <h2 class="text-2xl font-semibold text-gray-800 mb-6">
          {{ modoEdicion ? '✏️ Editar Empleado' : '➕ Nuevo Empleado' }}
        </h2>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Nombre</label>
            <input v-model="formulario.nombre" type="text" placeholder="Ej: Juan"
                   class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-indigo-400 focus:border-transparent outline-none transition" />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Apellido</label>
            <input v-model="formulario.apellido" type="text" placeholder="Ej: Pérez"
                   class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-indigo-400 focus:border-transparent outline-none transition" />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Puesto</label>
            <input v-model="formulario.puesto" type="text" placeholder="Ej: Desarrollador"
                   class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-indigo-400 focus:border-transparent outline-none transition" />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Salario</label>
            <input v-model="formulario.salario" type="number" placeholder="Ej: 25000"
                   class="w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-indigo-400 focus:border-transparent outline-none transition" />
          </div>
        </div>

        <div class="flex gap-4 mt-8">
          <button @click="guardarEmpleado"
                  class="flex-1 bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-600 hover:to-purple-700 text-white font-semibold py-3 px-6 rounded-xl shadow-lg hover:shadow-xl transition transform hover:-translate-y-0.5">
            {{ modoEdicion ? 'Actualizar Empleado' : 'Guardar Empleado' }}
          </button>

          <button v-if="modoEdicion" @click="limpiarFormulario"
                  class="px-6 py-3 rounded-xl border border-gray-300 text-gray-600 hover:bg-gray-50 transition">
            Cancelar
          </button>
        </div>
      </div>

      <!-- Lista de empleados -->
      <div class="bg-white rounded-3xl shadow-xl overflow-hidden border border-indigo-100">
        <div class="px-8 py-5 bg-gradient-to-r from-indigo-500 to-purple-600">
          <h2 class="text-xl font-semibold text-white">Lista de Empleados</h2>
        </div>

        <div v-if="cargando" class="p-10 text-center text-gray-500">
          Cargando empleados...
        </div>

        <div v-else-if="empleados.length === 0" class="p-10 text-center text-gray-500">
          No hay empleados registrados
        </div>

        <div v-else class="overflow-x-auto">
          <table class="w-full">
            <thead class="bg-gray-50 text-left text-sm text-gray-600">
              <tr>
                <th class="px-6 py-4 font-medium">ID</th>
                <th class="px-6 py-4 font-medium">Nombre</th>
                <th class="px-6 py-4 font-medium">Apellido</th>
                <th class="px-6 py-4 font-medium">Puesto</th>
                <th class="px-6 py-4 font-medium">Salario</th>
                <th class="px-6 py-4 font-medium text-center">Acciones</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-gray-100">
              <tr v-for="emp in empleados" :key="emp.id" class="hover:bg-indigo-50 transition">
                <td class="px-6 py-4 text-gray-700">{{ emp.id }}</td>
                <td class="px-6 py-4 font-medium text-gray-900">{{ emp.nombre }}</td>
                <td class="px-6 py-4 text-gray-700">{{ emp.apellido }}</td>
                <td class="px-6 py-4">
                  <span class="px-3 py-1 rounded-full text-xs font-medium bg-indigo-100 text-indigo-700">
                    {{ emp.puesto }}
                  </span>
                </td>
                <td class="px-6 py-4 text-gray-700">${{ Number(emp.salario).toLocaleString() }}</td>
                <td class="px-6 py-4">
                  <div class="flex justify-center gap-2">
                    <button @click="editarEmpleado(emp)"
                            class="px-3 py-1.5 bg-amber-100 text-amber-700 rounded-lg text-sm font-medium hover:bg-amber-200 transition">
                      Editar
                    </button>
                    <button @click="eliminarEmpleado(emp.id)"
                            class="px-3 py-1.5 bg-red-100 text-red-700 rounded-lg text-sm font-medium hover:bg-red-200 transition">
                      Eliminar
                    </button>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

    </div>
  </div>
</template>