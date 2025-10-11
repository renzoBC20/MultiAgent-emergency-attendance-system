#!/usr/bin/env python3
"""
Script de prueba para el sistema UGV con controlador de movimiento integrado
"""

import json
import time
import os

def create_test_mission():
    """Crea un mensaje de misión de prueba del UAV"""
    
    # Crear mission brief simplificado
    mission_brief = """
MISSION BRIEFING - UAV to UGV
ID: MISSION_TEST_001
Timestamp: 2025-01-10 15:30:00

--- ZONE INFO ---
Map Resolution: 640x480
Victims: 3
Obstacles: 2

--- VICTIMS DETECTED ---
Victim 1: Position=(150, 100), State=trapped, Priority=high
Victim 2: Position=(300, 200), State=injured, Priority=medium
Victim 3: Position=(450, 350), State=conscious, Priority=low

--- OBSTACLES DETECTED ---
Obstacle 1: Position=(220, 150), Type=debris, Risk=HIGH
Obstacle 2: Position=(380, 280), Type=fire, Risk=MEDIUM

--- OPTIMAL ROUTE ---
Distance: 520m
Time: 9min
Victims to visit: 3
Visit order: [1, 2, 3]

Puntos de ruta:
  1. (10, 10) - inicio
  2. (150, 100) - victima (ID: 1)
  3. (300, 200) - victima (ID: 2)
  4. (450, 350) - victima (ID: 3)

MISSION BRIEFING END
"""
    
    message = {
        "from": "UAV",
        "to": "UGV",
        "message_type": "MISSION_BRIEFING",
        "message_id": "MSG_TEST_001",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "mission_brief": mission_brief
    }
    
    # Guardar mensaje
    with open("uav_to_ugv_message.json", "w", encoding="utf-8") as f:
        json.dump(message, f, indent=2, ensure_ascii=False)
    
    print("📝 Mensaje de prueba creado:")
    print(f"   - 3 víctimas en diferentes posiciones")
    print(f"   - 2 obstáculos identificados")
    print(f"   - Ruta optimizada con 4 puntos")
    print(f"   - Resolución del mapa: 640x480")
    print()

def main():
    print("🧪 PRUEBA DEL SISTEMA UGV CON CONTROLADOR DE MOVIMIENTO")
    print("=" * 70)
    print()
    print("Este sistema demuestra:")
    print("  ✓ Integración del controlador de movimiento como nodo de LangGraph")
    print("  ✓ Comunicación secuencial entre Executor y Controller")
    print("  ✓ Generación de comandos (x,y) para movimiento del robot")
    print("  ✓ Protocolo de atención de víctimas al llegar a ubicación")
    print("  ✓ Confirmación de atención completada antes de continuar ruta")
    print()
    print("=" * 70)
    print()
    
    # Crear mensaje de prueba
    create_test_mission()
    
    print("🚀 Iniciando sistema UGV...")
    print()
    
    try:
        # Importar y ejecutar el sistema UGV
        from UGV_Agent import main as run_ugv
        run_ugv()
        
    except KeyboardInterrupt:
        print("\n🛑 Prueba interrumpida por usuario")
    except Exception as e:
        print(f"\n❌ Error en la prueba: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Limpiar archivo de prueba
        if os.path.exists("uav_to_ugv_message.json"):
            os.remove("uav_to_ugv_message.json")
            print("🧹 Archivo de prueba limpiado")
        
        print("\n✅ Prueba completada")

if __name__ == "__main__":
    main()

