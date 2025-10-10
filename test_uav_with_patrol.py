#!/usr/bin/env python3
"""
Script de prueba para el sistema UAV con patrullaje circular integrado
"""

def main():
    print("🧪 PRUEBA DEL SISTEMA UAV CON PATRULLAJE CIRCULAR")
    print("=" * 70)
    print()
    print("Este sistema demuestra:")
    print("  ✓ Patrullaje circular del UAV cubriendo el perímetro del área")
    print("  ✓ Generación de comandos (x,y) para movimiento del dron")
    print("  ✓ Recorrido completo antes de iniciar procesamiento de frames")
    print("  ✓ Integración del controlador como nodo de LangGraph")
    print()
    print("=" * 70)
    print()
    
    try:
        # Importar y ejecutar el sistema UAV
        from UAV_agent import main as run_uav
        run_uav()
        
    except KeyboardInterrupt:
        print("\n🛑 Prueba interrumpida por usuario")
    except Exception as e:
        print(f"\n❌ Error en la prueba: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n✅ Prueba completada")

if __name__ == "__main__":
    main()

