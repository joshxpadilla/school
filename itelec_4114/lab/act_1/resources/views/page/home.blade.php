<div>
    Homepage
    @foreach ($names as $name)
        <h1>{{ $name }} - {!! $name !!}</h1>
    @endforeach
</div>
