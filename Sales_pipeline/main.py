from src.orchestrator.pipeline_orchestrator import PipelineOrchestrator

if __name__ == "__main__":
    try:
        orchestrator = PipelineOrchestrator("data/input/sample_sales.csv")
        results = orchestrator.run()

        print("\n📊 ДАЙЫН НӘТИЖЕЛЕР:")
        print(f"   ✅ clean_sales.xlsx - {len(results['valid'])} дұрыс жазба")
        print(f"   ❌ errors.xlsx - {len(results['errors'])} қате жазба")
        if not results['duplicates'].empty:
            groups = results['duplicates']['group_id'].nunique()
            print(f"   🔄 {groups} дубликат тобы анықталды")

    except Exception as e:
        print(f"\n❌ ҚАТЕЛІК: {e}")
        print("\nТЕКСЕРУ ҰСЫНЫСТАРЫ:")
        print("1. data/input/sample_sales.csv файлы бар ма?")
        print("2. CSV файлында деректер бар ма? (бос емес)")
        print("3. python check_project.py - құрылымды тексеру")